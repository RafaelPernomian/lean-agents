#!/usr/bin/env python3
"""Score and rank items against weighted criteria, from a CSV.

Input CSV columns: item, then one column per criterion with scores 0-10.
Empty cells are unknown: they score at the criterion midpoint for ranking
but are flagged, never silently treated as zero. Weights come from
--weights name=value pairs; default weight is 1.

Example:
    python3 tools/triage.py examples/triage-input.csv \
        --weights deadline=3,value=3,blocker=2,visibility=1

Output: ranked table with total (0-100), unknown flags, and a sensitivity
note naming any pair whose order flips if all weights move 20 percent.
Standard library only. Requires Python 3.9+.
"""

import argparse
import csv
import math
import sys


def load(path, delimiter=","):
    try:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle, delimiter=delimiter, strict=True)
            header = reader.fieldnames or []
            rows = list(reader)
    except UnicodeDecodeError:
        raise ValueError(f"{path} is not valid UTF-8. Re-save it as UTF-8.")
    except csv.Error as error:
        raise ValueError(f"{path} is not readable as CSV: {error}")
    if "item" not in header:
        raise ValueError("CSV needs a header row with an 'item' column")
    criteria = [name for name in header if name != "item"]
    if not criteria:
        raise ValueError("CSV has no criterion columns besides 'item'")
    if any(not name.strip() for name in criteria):
        raise ValueError("CSV has a criterion column with an empty name")
    if not rows:
        raise ValueError("CSV has a header but no items to rank")
    duplicates = sorted({name for name in header if header.count(name) > 1})
    if duplicates:
        raise ValueError(f"duplicate columns in CSV header: {', '.join(duplicates)}")
    items = []
    seen = set()
    for number, row in enumerate(rows, start=2):
        if None in row:
            raise ValueError(f"line {number} has more fields than the header")
        if any(row.get(name) is None for name in header):
            raise ValueError(f"line {number} has fewer fields than the header")
        name = (row.get("item") or "").strip()
        if not name:
            raise ValueError(f"line {number} has an empty item name")
        if name in seen:
            raise ValueError(f"duplicate item in CSV: {name}")
        seen.add(name)
        scores = {}
        for name in criteria:
            raw = (row.get(name) or "").strip()
            if raw == "":
                scores[name] = None
            else:
                if "_" in raw:
                    raise ValueError(f"{row['item']}: {name}='{raw}' is not a number")
                try:
                    value = float(raw.replace(",", ".") if delimiter == ";" else raw)
                except ValueError:
                    raise ValueError(f"{row['item']}: {name}='{raw}' is not a number")
                if not math.isfinite(value) or not 0 <= value <= 10:
                    raise ValueError(f"{row['item']}: {name}={value} outside 0-10")
                scores[name] = value
        items.append({"item": row["item"], "scores": scores})
    return criteria, items


def total(scores, weights):
    scale = max(weights.values())
    weights = {name: weight / scale for name, weight in weights.items()}
    weighted = sum(
        (5.0 if scores[name] is None else scores[name]) * weights[name]
        for name in weights
    )
    maximum = sum(10 * weight for weight in weights.values())
    return 100 * weighted / maximum


def rank(items, weights):
    scored = [
        {**entry, "total": total(entry["scores"], weights),
         "unknown": [n for n, v in entry["scores"].items() if v is None]}
        for entry in items
    ]
    # Ties break toward fewer unknowns, then alphabetically: deterministic.
    return sorted(scored, key=lambda e: (-e["total"], len(e["unknown"]), e["item"]))


def sensitivity(items, weights):
    base = [e["item"] for e in rank(items, weights)]
    flips = []
    for factor in (0.8, 1.2):
        for name in weights:
            moved = dict(weights)
            moved[name] = weights[name] * factor
            order = [e["item"] for e in rank(items, moved)]
            if order != base:
                flips.append(f"{name} x{factor} reorders the list")
    return flips


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("csv", help="input CSV with item and criterion columns")
    parser.add_argument('--delimiter', default=',', help='CSV delimiter; use semicolon for Brazilian Excel exports')
    parser.add_argument('--capacity', type=int, default=0, help='top items that fit the period; draws a cut line')
    parser.add_argument("--weights", default="",
                        help="comma separated name=value pairs, default weight 1")
    args = parser.parse_args(argv)
    if args.delimiter == "\\t":
        args.delimiter = "\t"
    if len(args.delimiter) != 1:
        print("FAIL: --delimiter must be a single character", file=sys.stderr)
        return 1
    if args.capacity < 0:
        print("FAIL: --capacity cannot be negative", file=sys.stderr)
        return 1
    try:
        criteria, items = load(args.csv, args.delimiter)
        weights = {name: 1.0 for name in criteria}
        for pair in filter(None, args.weights.split(",")):
            if "=" not in pair:
                raise ValueError(f"--weights entry '{pair}' must look like name=value")
            name, value = pair.split("=", 1)
            name = name.strip()
            if name not in weights:
                raise ValueError(f"unknown criterion in --weights: {name}")
            if name in getattr(args, "_seen_weights", set()):
                raise ValueError(f"duplicate weight for criterion: {name}")
            args._seen_weights = getattr(args, "_seen_weights", set()) | {name}
            if "_" in value:
                raise ValueError(f"weight for {name} must be a positive number")
            weight = float(value)
            if not math.isfinite(weight) or weight <= 0:
                raise ValueError(f"weight for {name} must be a positive number")
            weights[name] = weight
    except (OSError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    scale = max(weights.values())
    weights = {name: weight / scale for name, weight in weights.items()}
    print(f"{'#':<4}{'total':<8}{'item':<40}unknown")
    for index, entry in enumerate(rank(items, weights), 1):
        unknown = ", ".join(entry["unknown"]) or "-"
        print(f"{index:<4}{round(entry['total'], 1):<8}{entry['item'][:38]:<40}{unknown}")
        if args.capacity and index == args.capacity:
            print(f"{'':<4}{'':<8}{'--- capacity cut: below this line waits ---':<40}")
    flips = sensitivity(items, weights)
    print()
    print("Sensitivity: " + ("; ".join(flips) if flips else
          "order is stable under 20 percent weight moves."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
