"""Bilder aus der echten Hausschrift (Partitur), für Zauberkreis, Wandinschrift und Wirken.
Quelle: tools/score-src/*.png, gesetzt vom Leywielder-Tablett (Seeker315/aeltharyn, partiturCanvas)
aus den Formeln der bekannten Zauber. Keine plain hand, keine erfundenen Zeichen.
Aufruf: python3 tools/score.py  (schreibt assets/score/ring.png, walls.png, funke.png)"""
import math, pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "score-src"
OUT = ROOT / "assets" / "score"
GOLD = (255, 224, 150)


def alpha(name):
    return np.asarray(Image.open(SRC / f"{name}.png").convert("RGBA"))[:, :, 3].astype(np.float32) / 255


def line_row(a):
    """Zeile der Linie: dort liegt am meisten Tinte nebeneinander."""
    return int(np.argmax((a > .5).sum(axis=1)))


def gold(a):
    h, w = a.shape
    img = np.zeros((h, w, 4), np.uint8)
    img[:, :, 0], img[:, :, 1], img[:, :, 2] = GOLD
    img[:, :, 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")


def sample(a, x, y):
    """bilinear, außerhalb = 0"""
    h, w = a.shape
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    out = np.zeros_like(x, dtype=np.float32)
    for dx, dy, wgt in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        xi, yi = x0 + dx, y0 + dy
        ok = (xi >= 0) & (xi < w) & (yi >= 0) & (yi < h)
        v = np.zeros_like(out)
        v[ok] = a[yi[ok], xi[ok]]
        out += v * wgt
    return out


def strip(names, gap):
    """Partituren hintereinander, alle Linien auf einer Höhe."""
    parts = [alpha(n) for n in names]
    rows = [line_row(a) for a in parts]
    up = max(rows)
    down = max(a.shape[0] - r for a, r in zip(parts, rows))
    W = sum(a.shape[1] for a in parts) + gap * len(parts)
    S = np.zeros((up + down, W), np.float32)
    x = gap // 2
    for a, r in zip(parts, rows):
        S[up - r:up - r + a.shape[0], x:x + a.shape[1]] = np.maximum(S[up - r:up - r + a.shape[0], x:x + a.shape[1]], a)
        x += a.shape[1] + gap
    return S, up


def ring(size=1216, view=304, r0=124.0):
    """Fünf Zauber rings um das Siegel geschrieben, oben nach außen, im Uhrzeigersinn zu lesen."""
    S, Y0 = strip(["Arcane_Missiles", "Conjure_Water", "Frostbolt", "Fireball", "Frost_Nova"], gap=140)
    u = 2 * math.pi * r0 / S.shape[1]          # Einheiten des Kreises je Pixel der Partitur
    px = view / size
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    X, Y = (xx + .5) * px - view / 2, (yy + .5) * px - view / 2
    r = np.hypot(X, Y)
    th = np.mod(np.arctan2(X, -Y), 2 * math.pi)   # 0 oben, im Uhrzeigersinn
    sx = th / (2 * math.pi) * S.shape[1]
    sy = Y0 + (r0 - r) / u
    a = sample(S, sx, sy)
    gold(a).save(OUT / "ring.png", optimize=True)
    return (S.shape[0] - Y0) * u, Y0 * u       # Ausdehnung nach innen und außen, in Einheiten


def walls(w=1600, h=1150, k=2):
    """Wandinschrift: wenige große Formeln, wie Zeilen an einer Saalwand. Nahtlos kachelbar."""
    T = np.zeros((h * k, w * k), np.float32)
    place = [("Arcane_Missiles", 120, 150, .44), ("Conjure_Water", 860, 330, .38), ("Blizzard", 60, 560, .40),
             ("Reading", 1080, 760, .42), ("Frost_Nova", 330, 930, .36), ("Candle", 980, 40, .34)]
    for name, x, y, sc in place:
        a = Image.fromarray((alpha(name) * 255).astype(np.uint8))
        a = a.resize((int(a.width * sc * k / 1), int(a.height * sc * k / 1)), Image.LANCZOS)
        A = np.asarray(a).astype(np.float32) / 255
        for dx in (-w, 0, w):
            for dy in (-h, 0, h):
                X0, Y0 = (x + dx) * k, (y + dy) * k
                xs, ys = max(0, X0), max(0, Y0)
                xe, ye = min(T.shape[1], X0 + A.shape[1]), min(T.shape[0], Y0 + A.shape[0])
                if xe > xs and ye > ys:
                    T[ys:ye, xs:xe] = np.maximum(T[ys:ye, xs:xe], A[ys - Y0:ye - Y0, xs - X0:xe - X0])
    gold(T).save(OUT / "walls.png", optimize=True)


def funke():
    gold(alpha("glyph_funke")).save(OUT / "funke.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    print("ring band inward/outward:", ring())
    walls()
    funke()
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size)
