#!/usr/bin/env python3
"""CDS fork: the SolidLab app icon (black plate, gold border, gold cube), drawn by Andrej Cesarek.

Reads solidlab-1024.png (also kept as solidlab.svg) and writes every export: Linux PNGs, Windows
.ico files, the macOS .icns, the web icon, and crates/viewport/src/app_icon_512.rgba (what
app_icon.rs draws the window icon from).
Run from the repository root: python3 assets/icons/app/shared/source/make_cds_icon.py
"""
import base64, io, os
from PIL import Image, ImageDraw

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "assets/icons/app/shared/source")
GOLD = (200, 169, 110)  # #C8A96E
OUT = os.path.join(ROOT, "assets/icons/app")


def build(n=1024):
    img = Image.open(os.path.join(SRC, "solidlab-1024.png")).convert("RGBA")
    return img if img.size == (n, n) else img.resize((n, n), Image.LANCZOS)


big = build(1024)
sz = lambda s: big.resize((s, s), Image.LANCZOS)

for s in (16, 24, 32, 48, 64, 128, 256, 512):
    p = f"{OUT}/linux/exports/hicolor/{s}x{s}/apps/io.tangencylabs.solidcraft.png"
    if os.path.exists(os.path.dirname(p)):
        sz(s).save(p, optimize=True)
for name in ("solidcraft.ico", "solidcraft-executable.ico"):
    big.resize((256, 256), Image.LANCZOS).save(f"{OUT}/windows/exports/{name}", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
big.save(f"{OUT}/macos/exports/icon.icns")
# iOS rounds the corners itself: a full-bleed black square.
tile = Image.new("RGBA", (180, 180), (10, 10, 10, 255))
tile.alpha_composite(sz(180))
tile.convert("RGB").save(f"{OUT}/web/apple-touch-icon.png", optimize=True)
buf = io.BytesIO()
sz(256).save(buf, "PNG", optimize=True)
open(f"{OUT}/web/solidcraft-icon.svg", "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="256" height="256" viewBox="0 0 256 256" role="img" aria-label="SolidLab">\n'
    f'  <image width="256" height="256" xlink:href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>\n'
    "</svg>\n"
)
open(f"{ROOT}/crates/viewport/src/app_icon_512.rgba", "wb").write(sz(512).tobytes())
print("icons written")
