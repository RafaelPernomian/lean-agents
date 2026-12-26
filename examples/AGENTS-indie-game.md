# AGENTS.md

<!-- Worked example based on a real indie project pattern; details are illustrative. --> (example: indie pixel art game)

## Project
- Goal: 2D side-scrolling cyberpunk noir pixel art game, dual protagonists, built in Godot 4.
- Stack: Godot 4, GDScript, ComfyUI for concept and parallax, hand cleanup for final sprites.
- Entry points: `scenes/`, `scripts/`, `assets/`

## Commands
- Run: open the project in Godot 4 and press F5
- Validate assets: `python3 tools/check_assets.py assets --frame 32x32 --import-dir` (checker from the lean-agents repo, vendored under tools/)

## Rules
- Final sprites are exact-size pixel art. Generated images are concept only until cleaned and approved.
- Respect the 8 GB VRAM ceiling for local image generation settings.
- Do not rename or resize assets silently. Report mismatches first.

## Quality gate
If a scene, sprite or system request lacks references, sizes or behavior rules, stop and ask. A generic placeholder that looks finished is worse than an honest stub.

## Done criterion
The scene runs, assets pass validation, and the change is described with what was tested in the editor.

## Skills
- `skills/godot-asset-check/SKILL.md` before importing any spritesheet.
- `skills/spec-first/SKILL.md` before a new mechanic or level.
