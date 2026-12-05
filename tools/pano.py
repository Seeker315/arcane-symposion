#!/usr/bin/env python3
"""Ingame-Panoramen (5120x1440, Quelle WebP q92 in tools/pano-src, PNG-Originale in den Projektdateien) als WebP in mehreren Breiten nach assets/img/.
Aufruf: python3 tools/pano.py"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "pano-src"
WIDTHS = [800, 1400, 2200]


def main():
    out = ROOT / "assets" / "img"
    out.mkdir(parents=True, exist_ok=True)
    for f in sorted(SRC.glob("*.webp")):
        im = Image.open(f).convert("RGB")
        for w in WIDTHS:
            h = round(im.height * w / im.width)
            p = out / f"{f.stem}-{w}.webp"
            im.resize((w, h), Image.LANCZOS).save(p, "WEBP", quality=78, method=6)
            print(p.relative_to(ROOT), p.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
