# SPEC: parallax background pipeline

Filled example of templates/SPEC.md from a real indie game project.
Names and numbers are illustrative of the format, not a public roadmap.

## Goal
Generate, clean and import tileable parallax background layers for a 2D
cyberpunk noir pixel art game, at a quality the art direction approves
without manual repainting of every layer.

## Users
The developer-artist building levels. Secondary: coding agents preparing
assets, who must never mark generated work as final.

## Scope
In:
- Distant skyline and midground layers, tileable horizontally.
- Cleanup pass: palette reduction, seam check, edge pixel removal.
- Godot import presets per layer type.

Out:
- Character sprites and animation. Different pipeline, different spec.
- Final art approval. A human approves; the pipeline proposes.

## Stack and constraints
- Godot 4, base resolution 640x360, integer scaling.
- Local generation on an 8 GB VRAM GPU. Models must fit with quantization
  or offloading; anything above the ceiling is out by definition.
- Generated images are concept until cleaned and approved.

## Milestones
1. One skyline layer generated, cleaned, imported and scrolling in engine.
2. Seam check automated: offset view with no visible discontinuity.
3. Three layers with parallax factors, reviewed in a test scene.

## Done criterion
- Layers tile horizontally with no visible seam at 200% zoom.
- Palette within the project palette or an approved extension.
- Import settings match the preset: filter off, lossless, no mipmaps.
- A level designer can add a layer without touching generation tools.

## Open questions
- Vertical tiling needed for tall levels? Owner: developer. Needed by milestone 3.
