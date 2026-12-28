#!/usr/bin/env python3
"""Validate PNG sprite assets for a Godot 4 pixel art project.

Standard library only: reads PNG headers directly, no Pillow needed.
Checks per file: valid PNG signature, dimensions divisible by the frame
size, alpha channel present (color type 4 or 6, or a tRNS chunk),
decompressed IDAT length matching the IHDR geometry (each scanline is
one filter byte plus its packed pixel bytes; Adam7 passes counted
separately), and naming in kebab-case. With --import-dir, also
checks that a matching .import file exists next to each asset, as Godot generates on import.

Example:
    python3 tools/check_assets.py assets/characters --frame 32x32

Exit code 0 when every asset passes, 1 listing each failure with
expected vs actual. Requires Python 3.9+.
"""

import argparse
import os
import re
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
COLOR_TYPES = {0: "grayscale", 2: "rgb", 3: "palette", 4: "grayscale+alpha", 6: "rgba"}
KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.png$")


CHANNELS = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
# Adam7 pass origins and steps: (x_start, y_start, x_step, y_step).
ADAM7 = ((0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
         (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2))


def expected_raw_length(width, height, color_type, bit_depth, interlace):
    """Bytes a valid IDAT stream decompresses to, filter bytes included."""
    bits_per_pixel = CHANNELS[color_type] * bit_depth

    def pass_bytes(pass_w, pass_h):
        if pass_w <= 0 or pass_h <= 0:
            return 0
        row = (pass_w * bits_per_pixel + 7) // 8
        return pass_h * (1 + row)

    if not interlace:
        return pass_bytes(width, height)
    total = 0
    for x_start, y_start, x_step, y_step in ADAM7:
        pass_w = (width - x_start + x_step - 1) // x_step if width > x_start else 0
        pass_h = (height - y_start + y_step - 1) // y_step if height > y_start else 0
        total += pass_bytes(pass_w, pass_h)
    return total


def read_png_header(path):
    """Parse PNG chunks with CRC and structural validation.

    Returns (width, height, color_type, has_trns). Raises ValueError
    with a plain message for truncated or invalid files. This validates
    structure and that IDAT decompresses; pixel rows are not decoded.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("not a PNG file")
    width = height = color_type = bit_depth = interlace = None
    has_trns = seen_idat = seen_iend = seen_plte = False
    trns_length = 0
    plte_entries = 0
    idat_data = b""
    idat_ended = False
    offset = len(PNG_SIGNATURE)
    first = True
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk = data[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(data):
            raise ValueError(f"truncated PNG: chunk {chunk!r} overruns file")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        if zlib.crc32(data[offset + 4:end - 4]) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"corrupt PNG: CRC mismatch in chunk {chunk.decode('ascii', 'replace')}")
        if first and chunk != b"IHDR":
            raise ValueError("invalid PNG: first chunk is not IHDR")
        if not all(65 <= byte <= 90 or 97 <= byte <= 122 for byte in chunk):
            raise ValueError("invalid PNG: chunk type is not alphabetic")
        known = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA",
                 b"cHRM", b"sRGB", b"iCCP", b"tEXt", b"zTXt", b"iTXt",
                 b"bKGD", b"pHYs", b"sBIT", b"sPLT", b"hIST", b"tIME"}
        if chunk not in known and 65 <= chunk[0] <= 90:
            raise ValueError(f"invalid PNG: unknown critical chunk {chunk!r}")
        if chunk[2] & 0x20:
            raise ValueError("invalid PNG: reserved bit violated in chunk type")
        if chunk in (b"PLTE", b"tRNS") and seen_idat:
            raise ValueError(f"invalid PNG: {chunk.decode()} after IDAT")
        if chunk == b"PLTE" and seen_plte:
            raise ValueError("invalid PNG: duplicate PLTE chunk")
        first = False
        if chunk == b"IHDR":
            if width is not None:
                raise ValueError("invalid PNG: duplicate IHDR chunk")
            if length != 13:
                raise ValueError("invalid PNG: IHDR length is not 13")
            width, height = struct.unpack(">II", data[offset + 8:offset + 16])
            bit_depth = data[offset + 16]
            color_type = data[offset + 17]
            if data[offset + 18] != 0 or data[offset + 19] != 0:
                raise ValueError("invalid PNG: compression and filter must be 0")
            interlace = data[offset + 20]
            if interlace not in (0, 1):
                raise ValueError("invalid PNG: interlace must be 0 or 1")
        elif chunk == b"PLTE":
            seen_plte = True
            if length == 0 or length % 3 or length // 3 > 256:
                raise ValueError("invalid PNG: PLTE length must be 3 to 768, multiple of 3")
            plte_entries = length // 3
        elif chunk == b"tRNS":
            if has_trns:
                raise ValueError("invalid PNG: duplicate tRNS chunk")
            has_trns = True
            trns_length = length
        elif chunk == b"IDAT":
            if idat_ended:
                raise ValueError("invalid PNG: IDAT chunks must be consecutive")
            seen_idat = True
            idat_data += data[offset + 8:end - 4]
        elif chunk == b"IEND":
            if length != 0:
                raise ValueError("invalid PNG: IEND must be empty")
            if end != len(data):
                raise ValueError("invalid PNG: data after IEND")
            seen_iend = True
            break
        if seen_idat and chunk != b"IDAT":
            idat_ended = True
        offset = end
    if width is None:
        raise ValueError("PNG has no IHDR chunk")
    if width > 2**31 - 1 or height > 2**31 - 1:
        raise ValueError(f"invalid PNG dimensions {width}x{height}")
    if width == 0 or height == 0:
        raise ValueError(f"invalid PNG dimensions {width}x{height}")
    valid_depths = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8),
                    4: (8, 16), 6: (8, 16)}
    if color_type not in valid_depths:
        raise ValueError(f"invalid PNG color type {color_type}")
    if bit_depth not in valid_depths[color_type]:
        raise ValueError(
            f"invalid PNG bit depth {bit_depth} for color type {color_type}")
    if seen_plte and color_type in (0, 4):
        raise ValueError("invalid PNG: PLTE not allowed for this color type")
    if has_trns and color_type in (4, 6):
        raise ValueError("invalid PNG: tRNS not allowed when alpha exists")
    if has_trns and color_type == 2 and trns_length != 6:
        raise ValueError("invalid PNG: tRNS must be 6 bytes for RGB")
    if has_trns and color_type == 0 and trns_length != 2:
        raise ValueError("invalid PNG: tRNS must be 2 bytes for grayscale")
    if has_trns and color_type == 3 and trns_length > plte_entries:
        raise ValueError("invalid PNG: tRNS longer than PLTE")
    if seen_idat:
        expected = expected_raw_length(width, height, color_type,
                                       bit_depth, interlace)
        try:
            # Count in fixed blocks and discard them. The expected
            # length comes from the file header, so storing the whole
            # output would let a crafted header force a huge
            # allocation from a tiny compressed stream.
            stream = zlib.decompressobj()
            total = 0
            pending = idat_data
            while True:
                block = stream.decompress(pending, 65536)
                total += len(block)
                # Stop at end of stream: feeding unconsumed_tail back
                # into a finished stream repeats forever, because
                # decompress returns empty and keeps the tail.
                if total > expected or stream.eof or not block:
                    break
                pending = stream.unconsumed_tail
                if not pending:
                    break
            if total == expected and (not stream.eof or stream.unused_data):
                raise ValueError(
                    "corrupt PNG: IDAT stream is truncated or has trailing data")
        except zlib.error:
            raise ValueError("corrupt PNG: IDAT data does not decompress")
        if total != expected:
            shown = f"more than {expected}" if total > expected else str(total)
            unit = "byte" if total == 1 else "bytes"
            raise ValueError(
                f"corrupt PNG: decompressed IDAT is {shown} {unit}, "
                f"expected {expected} for {width}x{height} "
                f"color type {color_type} bit depth {bit_depth}"
                + (" interlaced" if interlace else ""))
    if color_type == 3 and not seen_plte:
        raise ValueError("palette PNG without PLTE chunk")
    if not seen_idat:
        raise ValueError("truncated PNG: no IDAT chunk")
    if not seen_iend:
        raise ValueError("truncated PNG: no IEND chunk")
    return width, height, color_type, has_trns


def check_file(path, frame_w, frame_h, need_import, profile="sprite"):
    problems = []
    name = os.path.basename(path)
    if not KEBAB_RE.match(name):
        problems.append(f"name '{name}' is not kebab-case .png")
    try:
        width, height, color_type, has_trns = read_png_header(path)
    except (OSError, ValueError) as error:
        return problems + [str(error)]
    if profile == "parallax":
        if width % frame_w:
            problems.append(
                f"parallax width {width} not divisible by tile width {frame_w}"
            )
    elif width % frame_w or height % frame_h:
        problems.append(
            f"size {width}x{height} not divisible by frame {frame_w}x{frame_h}"
        )
    if color_type not in (4, 6) and not has_trns:
        problems.append(
            f"no alpha channel (color type {color_type} "
            f"{COLOR_TYPES.get(color_type, 'unknown')}, no tRNS)"
        )
    if need_import:
        import_path = path + ".import"
        if not os.path.isfile(import_path):
            problems.append("missing Godot .import file next to asset")
        else:
            with open(import_path, encoding="utf-8", errors="replace") as handle:
                settings = handle.read()
            if "compress/mode=0" not in settings.replace(" ", ""):
                problems.append(".import compression is not Lossless (compress/mode=0)")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", help="asset file or folder to check")
    parser.add_argument("--frame", default="32x32",
                        help="frame size as WIDTHxHEIGHT, default 32x32")
    parser.add_argument("--profile", choices=("sprite", "tileset", "parallax"),
                        default="sprite",
                        help="parallax checks width only; sprite and tileset check both axes")
    parser.add_argument("--import-dir", action="store_true",
                        help="also require a .import file per asset")
    args = parser.parse_args(argv)
    try:
        frame_w, frame_h = (int(part) for part in args.frame.lower().split("x"))
        if frame_w <= 0 or frame_h <= 0:
            raise ValueError
    except ValueError:
        print("FAIL: --frame must look like 32x32 with positive sizes", file=sys.stderr)
        return 1
    if os.path.isdir(args.path):
        files = sorted(
            os.path.join(folder, name)
            for folder, _sub, names in os.walk(args.path)
            for name in names if name.lower().endswith(".png")
        )
    else:
        files = [args.path]
    if not files:
        print(f"FAIL: no PNG files under {args.path}", file=sys.stderr)
        return 1
    failures = 0
    for path in files:
        problems = check_file(path, frame_w, frame_h, args.import_dir, args.profile)
        if problems:
            failures += 1
            for problem in problems:
                print(f"FAIL: {path}: {problem}")
        else:
            print(f"OK: {path}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
