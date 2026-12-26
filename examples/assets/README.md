# Example assets

Synthetic PNGs generated for this repository so the asset checker demo
runs for real. `hero-idle.png` is a 128x32 RGBA strip, four 32x32 frames.
`skyline-far.png` is a 256x64 parallax layer.

```bash
python3 tools/check_assets.py examples/assets --frame 32x32
python3 tools/check_assets.py examples/assets/skyline-far.png --frame 32x32 --profile parallax
```
