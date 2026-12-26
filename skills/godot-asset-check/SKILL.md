---
name: godot-asset-check
description: Use when validating pixel art or sprite assets for a Godot 4 project: dimensions, palette, transparency, naming and import settings. Catches assets that look fine in an editor and break in engine. Do not use for gameplay code or scene logic; this skill validates asset files and import settings only.
---

# Godot asset check

## Use when
- New sprites, tilesets or parallax layers are entering the project.
- Assets come from generation tools and need cleanup before they are final.
- Animation frames must align across a spritesheet.

## Inputs
- The asset files and the project spec: base resolution, sprite size, palette, naming convention.
- Import settings the project standardizes on (filter, mipmaps, compression).

## Workflow
1. Inventory the files: name, dimensions, format. Flag anything off-spec before opening an editor.
2. Check dimensions against the grid: width and height divisible by frame size, no stray pixels on edges.
3. Check transparency: real alpha channel, no white or checkerboard baked in, semi-transparent edge pixels flagged for pixel art.
4. Check palette: colors within the project palette or an approved extension, no accidental near-duplicate colors from generation or compression.
5. Check naming against convention: character, action, frame index, consistent case and separators.
6. Check Godot import settings per asset type: filter off for crisp pixel art, mipmaps only where scaling needs them, lossless compression for sprites.
7. Report pass or fail per asset with the exact fix. Generated images are concept until cleaned and approved; never mark them final by default.

## Automated vs manual
The checker automates dimensions, alpha presence, naming and, with
--import-dir, Lossless compression in the .import file. Profiles matter:
sprite and tileset check both axes against the frame; parallax checks
width only, because layer height is artistic, not grid-bound. Palette
drift, stray edge pixels and semi-transparent fringes are manual checks
today; the report must say which checks ran and which were visual.

## Output
A per-asset report: file, checks passed, failures with exact values (expected vs actual), and the fix for each failure.

## Commands
```bash
python3 tools/check_assets.py assets/characters --frame 32x32 --import-dir
python3 tools/check_assets.py assets/parallax --frame 32x32 --profile parallax
```

The checker reads PNG headers with the standard library: dimensions
divisible by frame size, alpha channel present, kebab-case naming and
a Godot .import file beside each asset. In Godot 4 import settings for
pixel art, the values that matter are filter set to Nearest and
compression set to Lossless; anything else blurs or artifacts sprites
that looked perfect in the editor. The checker verifies Lossless in the
.import file; the Nearest filter is a manual check today.

Chains: a visual asset symptom starts here, not in debugging; import settings before code.

## Pitfalls
- Approving by thumbnail; pixel problems hide at small size.
- Linear filtering left on, turning crisp sprites into blur.
- Palette drift across frames of the same animation.
- Treating a generated image as a final asset without cleanup.

## Done when
- Checker command and exit code recorded in the report.
- Report lists which checks ran automated and which were visual,
  including the Nearest filter as visual until automated.
- Every failing asset names the exact fix.
