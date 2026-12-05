"""Gezeichnete Zeichen der Hausschrift: Dichtekreise, warm/kühl, bewegt, Funke, Stimmzeichen, Kerben.
Daraus entstehen der Zauberkreis um das Siegel (Startseite) und die verborgene Wandinschrift
(assets/inscription.svg), die nur im Licht des Zeigers sichtbar wird.
Alle Zeichen in einem 12er-Kasten um (0,0), oben = nach außen."""
import math, random

GOLD = "#bdb6ff"  # arkane Variante: Silberviolett


def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def density(k, r=4.4):
    """Dichtekreis: k von 0 (zerstreut) bis 4 (ganz gesammelt)."""
    out = f'<circle r="{r}"/>'
    if k == 4:
        out += f'<circle r="{f(r - 1.4)}" class="fill"/>'
    elif k:
        a = k / 4 * 2 * math.pi
        x, y = r * math.sin(a), -r * math.cos(a)
        large = 1 if k > 2 else 0
        out += f'<path class="fill" d="M0,0 L0,{f(-r)} A{r},{r} 0 {large} 1 {f(x)},{f(y)} Z"/>'
    return out


GLYPH = {
    "warm": '<path d="M-3.6,2.2 L0,-3 L3.6,2.2"/>',
    "cool": '<path d="M-3.6,-2.2 L0,3 L3.6,-2.2"/>',
    "warm2": '<path d="M-3.6,0.4 L0,-4.4 L3.6,0.4 M-3.6,4 L0,-0.8 L3.6,4"/>',
    "wave": '<path d="M-5.5,0.6 Q-2.75,-3.4 0,0.6 T5.5,0.6"/>',
    "spark": '<path class="fill" d="M0,-5 L1.1,-1.1 L5,0 L1.1,1.1 L0,5 L-1.1,1.1 L-5,0 L-1.1,-1.1Z"/>',
    "psi": '<path d="M-3.6,-3.6 Q-3.6,1.6 0,1.6 Q3.6,1.6 3.6,-3.6 M0,-5 V5"/>',
    "kerb": '<path d="M0,-4 V4"/>',
    "dots": '<g class="fill"><circle cx="-3.4" r=".9"/><circle r=".9"/><circle cx="3.4" r=".9"/></g>',
    "fermata": '<path d="M-4.6,2 A4.6,4.6 0 0 1 4.6,2"/><circle class="fill" cy="1" r="1"/>',
    "rest": '<path d="M-3,-4 V4 M3,-4 V4"/>',
    "curl": '<path d="M-5,2 L1.5,2 A2.6,2.6 0 1 0 -1.1,-0.6"/>',
    "wedge": '<path d="M4,-4 L-4,0 L4,4"/>',
    "basin": '<path d="M-4.5,-3 V2.5 H4.5 V-3"/>',
    "node": '<path d="M0,-3.6 L2.6,0 L0,3.6 L-2.6,0Z"/>',
}
for k in range(5):
    GLYPH[f"d{k}"] = density(k)

# Ein Satz in der Hausschrift, ringsum geschrieben: Zustand, Stufe, Zustand ...
PHRASE = ["d0", "dots", "wave", "kerb", "d1", "warm", "spark", "rest", "d2", "dots", "psi", "kerb",
          "d3", "cool", "wave", "fermata", "d4", "spark", "warm2", "kerb", "node", "d1", "wedge", "dots",
          "d2", "wave", "basin", "kerb", "d3", "psi", "curl", "spark"]


def ring_glyphs(r, phrase=PHRASE, scale=1.0, cls="g"):
    n = len(phrase)
    out = []
    for i, g in enumerate(phrase):
        a = i / n * 360
        rad = math.radians(a)
        x, y = r * math.sin(rad), -r * math.cos(rad)
        out.append(f'<g class="{cls}" style="--i:{i}" transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({scale})">{GLYPH[g]}</g>')
    return "".join(out)


def poly(r, n, rot=0.0):
    pts = []
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        pts.append(f"{f(r * math.sin(a))},{f(-r * math.cos(a))}")
    return " ".join(pts)


def hero_circle():
    """Zauberkreis ums Siegel. Äußerer Ring mit Schriftband dreht langsam, innerer Stern gegenläufig.
    Jede Linie hat pathLength=1, damit sie sich beim Laden selbst zeichnet."""
    ticks = []
    for i in range(72):
        a = math.radians(i * 5)
        r1, r2 = (146, 141) if i % 6 else (148, 139)
        ticks.append(f"M{f(r1 * math.sin(a))},{f(-r1 * math.cos(a))} L{f(r2 * math.sin(a))},{f(-r2 * math.cos(a))}")
    nodes = "".join(
        f'<g class="nd" transform="rotate({k * 45}) translate(0 -112)">{GLYPH["node"]}</g>' for k in range(8))
    return f"""<svg class="ring" viewBox="-152 -152 304 304" aria-hidden="true">
<g class="outer"><circle class="ink" pathLength="1" r="136" style="--d:.0s"/><circle class="ink" pathLength="1" r="116" style="--d:.25s"/>
<path class="ink faint" pathLength="1" d="{' '.join(ticks)}" style="--d:.5s"/>
<g class="band">{ring_glyphs(126)}</g></g>
<g class="inner"><polygon class="ink" pathLength="1" points="{poly(112, 4)}" style="--d:.7s"/><polygon class="ink" pathLength="1" points="{poly(112, 4, 45)}" style="--d:.9s"/>
<circle class="ink faint" pathLength="1" r="104" style="--d:1.1s"/>{nodes}</g>
</svg>"""


def inscription_tile(w=1400, h=1000, seed=7):
    """Wandinschrift: Kreise, Partituren, Sterne und Sternbilder, als nahtlos kachelbares Muster."""
    rnd = random.Random(seed)
    parts = []

    def circle_diagram(cx, cy, r):
        s = [f'<g transform="translate({cx} {cy})">',
             f'<circle r="{r}"/><circle r="{r - 22}"/><circle r="{r * .42:.0f}" stroke-dasharray="2 6"/>']
        n = max(14, int(r / 7))
        phrase = [rnd.choice(PHRASE) for _ in range(n)]
        s.append(ring_glyphs(r - 11, phrase, .95, "w"))
        for k in range(rnd.choice([3, 5, 6])):
            a = rnd.random() * 6.283
            s.append(f'<path d="M0,0 L{f((r - 22) * math.sin(a))},{f(-(r - 22) * math.cos(a))}"/>')
        s.append(f'<polygon points="{poly(r - 22, rnd.choice([3, 5, 6]), rnd.random() * 60)}"/>')
        s.append("</g>")
        return "".join(s)

    def score(x, y, length):
        """Partitur: oben Zustände, unten Stufen, die Linie dazwischen endet eingerollt."""
        s = [f'<g transform="translate({x} {y})"><path d="M0,0 H{length} m0,0 a6,6 0 1 0 -6,-6"/>']
        cx = 18
        while cx < length - 30:
            top = rnd.choice(["d0", "d1", "d2", "d3", "d4", "warm", "cool", "wave", "spark", "psi"])
            s.append(f'<g transform="translate({cx} -13)">{GLYPH[top]}</g>')
            bot = rnd.choice(["kerb", "dots", "rest", "wedge", "basin", "fermata"])
            s.append(f'<g transform="translate({cx + 13} 13)">{GLYPH[bot]}</g>')
            cx += rnd.randint(30, 44)
        s.append("</g>")
        return "".join(s)

    def star(cx, cy, r):
        nodes = "".join(f'<g transform="rotate({k * 45}) translate(0 {-r})">{GLYPH["node"]}</g>' for k in range(8))
        return (f'<g transform="translate({cx} {cy})"><polygon points="{poly(r, 4)}"/><polygon points="{poly(r, 4, 45)}"/>'
                f'<circle r="{f(r * .76)}"/><circle r="{f(r * 1.08)}" stroke-dasharray="1 5"/>{nodes}</g>')

    def constellation(pts):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        dots = "".join(f'<g transform="translate({x} {y}) scale(.7)">{GLYPH["spark"]}</g>' for x, y in pts)
        return f'<path d="{d}" stroke-dasharray="3 5"/>{dots}'

    def place(fn, x, y, *a):
        # an den Rändern doppelt setzen, damit die Kachel nahtlos bleibt
        for dx in (-w, 0, w):
            for dy in (-h, 0, h):
                if -460 < x + dx < w + 30 and -260 < y + dy < h + 260:
                    parts.append(fn(x + dx, y + dy, *a))

    place(circle_diagram, 290, 280, 190)
    place(circle_diagram, 1060, 760, 150)
    place(circle_diagram, 720, 520, 80)
    place(star, 1110, 220, 120)
    place(star, 260, 820, 80)
    place(score, 560, 110, 420)
    place(score, 470, 900, 360)
    place(score, 860, 420, 300)
    parts.append(constellation([(560, 260), (620, 300), (700, 280), (760, 330), (740, 390)]))
    parts.append(constellation([(90, 520), (150, 560), (130, 620), (210, 650)]))
    parts.append(constellation([(1240, 480), (1300, 540), (1270, 600), (1350, 640)]))
    body = "".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<g fill="none" stroke="{GOLD}" stroke-width=".9" stroke-linecap="round" stroke-linejoin="round">'
            f'<style>.fill{{fill:{GOLD};stroke:none}}</style>{body}</g></svg>')
