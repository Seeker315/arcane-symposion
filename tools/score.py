"""Bilder aus der echten Hausschrift, für Glyphenring ums Siegel, Wandinschrift und Wirken.
Quelle: tools/score-src/*.png, gesetzt vom Leywielder-Tablett (Seeker315/aeltharyn, partiturCanvas)
aus den Formeln der bekannten Zauber. Keine plain hand, keine erfundenen Zeichen.
Aufruf: python3 tools/score.py  (schreibt assets/score/ring.png, walls-line.png, walls-glyphs.png, funke.png, glyphs.png)"""
import math, pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "score-src"
OUT = ROOT / "assets" / "score"
INK = (255, 255, 255)   # nur Maske: die Farbe kommt aus dem CSS (--ink-ring, --ink-walls, --ink-spark)


def alpha(name):
    return np.asarray(Image.open(SRC / f"{name}.png").convert("RGBA"))[:, :, 3].astype(np.float32) / 255


def line_row(a):
    """Zeile der Linie: dort liegt am meisten Tinte nebeneinander."""
    return int(np.argmax((a > .5).sum(axis=1)))


def gold(a):
    h, w = a.shape
    img = np.zeros((h, w, 4), np.uint8)
    img[:, :, 0], img[:, :, 1], img[:, :, 2] = INK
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


def line_mask(A):
    """Die ganze Linie einer Formel, auch wo sie eine Stufe macht: alles, was mit den Linienzeilen
    zusammenhängt (Flutfüllung). So wächst sie beim Schreiben ohne Lücke, die erst später gefüllt wird."""
    from PIL import ImageDraw
    cnt = (A > .5).sum(axis=1)
    rows = np.nonzero(cnt > .45 * cnt.max())[0]
    B = Image.fromarray(np.where(A > .25, 255, 0).astype(np.uint8)).copy()
    for y in rows:   # nur aus langen waagrechten Strichen säen, nicht aus Zeichen, die zufällig in der Zeile liegen
        on = np.concatenate([[0], (A[y] > .5).astype(int), [0]])
        st, en = np.nonzero(np.diff(on) == 1)[0], np.nonzero(np.diff(on) == -1)[0]
        for a, b in zip(st, en):
            if b - a >= 60 and B.getpixel((int(a), int(y))) == 255:
                ImageDraw.floodfill(B, (int(a), int(y)), 128)
    M = (np.asarray(B) == 128)
    # weicher Rand: Nachbarn der Linie mitnehmen, damit die Kanten nicht ausfransen
    M = M | np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1)
    return M.astype(np.float32)


def walls(w=1600, h=1150, k=2):
    """Wandinschrift: wenige große Formeln, wie Zeilen an einer Saalwand. Nahtlos kachelbar."""
    T = np.zeros((h * k, w * k), np.float32)
    L = np.zeros_like(T)   # nur die Linien, damit sie sich zuerst ziehen und die Zeichen danach geschrieben werden
    place = [("Arcane_Missiles", 120, 150, .44), ("Conjure_Water", 860, 330, .38), ("Blizzard", 60, 560, .40),
             ("Reading", 1080, 760, .42), ("Frost_Nova", 330, 930, .36), ("Candle", 980, 40, .34)]
    for name, x, y, sc in place:
        a = Image.fromarray((alpha(name) * 255).astype(np.uint8))
        a = a.resize((int(a.width * sc * k / 1), int(a.height * sc * k / 1)), Image.LANCZOS)
        A = np.asarray(a).astype(np.float32) / 255
        AL = A * line_mask(A)
        for dx in (-w, 0, w):
            for dy in (-h, 0, h):
                X0, Y0 = (x + dx) * k, (y + dy) * k
                xs, ys = max(0, X0), max(0, Y0)
                xe, ye = min(T.shape[1], X0 + A.shape[1]), min(T.shape[0], Y0 + A.shape[0])
                if xe > xs and ye > ys:
                    T[ys:ye, xs:xe] = np.maximum(T[ys:ye, xs:xe], A[ys - Y0:ye - Y0, xs - X0:xe - X0])
                    L[ys:ye, xs:xe] = np.maximum(L[ys:ye, xs:xe], AL[ys - Y0:ye - Y0, xs - X0:xe - X0])
    gold(L).save(OUT / "walls-line.png", optimize=True)
    gold(np.clip(T - L, 0, 1)).save(OUT / "walls-glyphs.png", optimize=True)


def funke():
    gold(alpha("glyph_funke")).save(OUT / "funke.png", optimize=True)


DOTS = {0: [], 1: [(61, 35)], 2: [(51, 34), (71, 34)], 3: [(43, 32), (61, 35), (79, 32)],
        4: [(36, 30), (53, 35), (70, 35), (87, 30)]}   # wie im Tablett (leyCondition)


def bowl(n):
    """Schale der Hausschrift mit n Punkten: wie gesammelt (0 locker bis 4 ganz)."""
    a = alpha("glyph_bowl").copy()
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    for x, y in DOTS[n]:
        a = np.maximum(a, np.clip(6.5 - np.hypot(xx - (x - 4), yy - (y - 4)), 0, 1))
    return a


def compose(parts, w, h):
    """Zeichen übereinanderlegen wie im Tablett: parts = [(name oder Feld, x, y)]."""
    C = np.zeros((h, w), np.float32)
    for g, x, y in parts:
        a = alpha(g) if isinstance(g, str) else g
        ys, xs = max(0, y), max(0, x)
        ye, xe = min(h, y + a.shape[0]), min(w, x + a.shape[1])
        C[ys:ye, xs:xe] = np.maximum(C[ys:ye, xs:xe], a[ys - y:ye - y, xs - x:xe - x])
    return C


def warm(n):
    """Schale mit Wärmestrich darüber (˄), wie leyCondition: Strich über der Mitte der Schale."""
    return compose([(bowl(n), 0, 99), ("glyph_RISE", 62 - 18, 0)], 124, 167)


def cool(n):
    """Schale mit Haken darunter (˅)."""
    return compose([(bowl(n), 0, 0), ("glyph_HANG", 62 - 13, 72)], 124, 159)


def stage(ticks):
    """Stufenstrich mit Kerben darüber (Schläge), wie leyStage."""
    return compose([("glyph_STROKE", 0, 56)] + [("glyph_TICK", 35 + i * 28, 4) for i in range(ticks)], 223, 110)


# Glyphenring nach dem Discord-Icon des Symposion, im Uhrzeigersinn ab oben
ICON_RING = [(lambda: warm(0), 1.15), (lambda: alpha("glyph_TAIL"), .9), (lambda: alpha("glyph_B05"), 1.1),
             (lambda: stage(3), 1.05), (lambda: cool(1), 1.1), (lambda: alpha("glyph_B04"), 1.0),
             (lambda: alpha("glyph_A12"), 1.0), (lambda: alpha("glyph_A08"), .95), (lambda: warm(1), 1.15),
             (lambda: alpha("glyph_B06"), 1.0), (lambda: alpha("glyph_A07"), .9), (lambda: stage(3), 1.05),
             (lambda: warm(3), 1.15), (lambda: alpha("glyph_B03"), 1.0), (lambda: alpha("glyph_A13"), 1.0),
             (lambda: alpha("glyph_B07"), 1.0)]


def glyph_ring(size=1216, view=304, r0=124.0, h_units=17.0):
    """Glyphenring wie das Siegel im Discord-Icon: sechzehn Zeichen der Hausschrift in gleichem Abstand,
    oben nach außen gestellt. Kein Schriftband, kein plain hand."""
    px = size / view
    canvas = np.zeros((size, size), np.float32)
    n = len(ICON_RING)
    for i, (make, rel) in enumerate(ICON_RING):
        a = make()
        im = Image.fromarray((a * 255).astype(np.uint8))
        longest = max(im.width, im.height)
        sc = h_units * rel * px / longest
        im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
        ang = i * 360 / n
        rot = im.rotate(-ang, resample=Image.BICUBIC, expand=True)
        cx = size / 2 + r0 * px * math.sin(math.radians(ang))
        cy = size / 2 - r0 * px * math.cos(math.radians(ang))
        x0, y0 = round(cx - rot.width / 2), round(cy - rot.height / 2)
        A = np.asarray(rot).astype(np.float32) / 255
        canvas[y0:y0 + A.shape[0], x0:x0 + A.shape[1]] = np.maximum(canvas[y0:y0 + A.shape[0], x0:x0 + A.shape[1]], A)
    gold(canvas).save(OUT / "ring.png", optimize=True)


SPRITES = ["A07", "A08", "A12", "A13", "B03", "B04", "B05", "B06", "B07", "HANG", "RISE", "TAIL",
           "bowl", "fermate", "funke", "psi"]


def sprites(cell=96, pad=8):
    """Zeichenbogen 4x4 für die Glyphen am Mauszeiger (arcane.js): je Zelle eine echte Glyphe des Tabletts."""
    T = np.zeros((cell * 4, cell * 4), np.float32)
    for i, n in enumerate(SPRITES):
        a = alpha(f"glyph_{n}")
        ys, xs = np.nonzero(a > .05)
        a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        sc = (cell - 2 * pad) / max(a.shape)
        im = Image.fromarray((a * 255).astype(np.uint8)).resize((max(1, int(a.shape[1] * sc)), max(1, int(a.shape[0] * sc))), Image.LANCZOS)
        A = np.asarray(im).astype(np.float32) / 255
        x0 = (i % 4) * cell + (cell - A.shape[1]) // 2
        y0 = (i // 4) * cell + (cell - A.shape[0]) // 2
        T[y0:y0 + A.shape[0], x0:x0 + A.shape[1]] = A
    gold(T).save(OUT / "glyphs.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    glyph_ring(r0=126.0, h_units=14.0)
    walls()
    funke()
    sprites()
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size)
