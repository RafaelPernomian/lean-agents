---
name: godot-asset-check
description: Use when validating pixel art or sprite assets for a Godot 4 project: dimensions, palette, transparency, naming and import settings. Catches assets that look fine in an editor and break in engine.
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

## Output
A per-asset report: file, checks passed, failures with exact values (expected vs actual), and the fix for each failure.

## Pitfalls
- Approving by thumbnail; pixel problems hide at small size.
- Linear filtering left on, turning crisp sprites into blur.
- Palette drift across frames of the same animation.
- Treating a generated image as a final asset without cleanup.

## Done when
- Every asset has a pass or a named failure with expected vs actual.
- Import settings match the project standard per asset type.
- No generated asset is marked final without cleanup and approval.
