"""Zauberkreis ums Siegel (Startseite): die Geometrie des alten Kreises (Ringe, Gradskala, doppeltes Quadrat,
acht Knoten) mit den sechzehn Zeichen des Discord-Icons im Schriftband. Die Zeichen sind echte Glyphen des
Leywielder-Tabletts, von tools/score.py gelegt (assets/score/ring.png, als Maske; Farbe aus --ink-ring).
Keine plain hand, keine erfundenen Zeichen."""
import math


def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def poly(r, n, rot=0.0):
    return " ".join(f"{f(r * math.sin(math.radians(rot + i * 360 / n)))},{f(-r * math.cos(math.radians(rot + i * 360 / n)))}"
                    for i in range(n))


def hero_circle():
    """Äußerer Ring mit Schriftband dreht langsam, innerer Stern gegenläufig.
    Jede Linie hat pathLength=1, damit sie sich beim Laden selbst zeichnet."""
    ticks = []
    for i in range(72):
        a = math.radians(i * 5)
        r1, r2 = (146, 141) if i % 6 else (148, 139)
        ticks.append(f"M{f(r1 * math.sin(a))},{f(-r1 * math.cos(a))} L{f(r2 * math.sin(a))},{f(-r2 * math.cos(a))}")
    node = '<path d="M0,-3.6 L2.6,0 L0,3.6 L-2.6,0Z"/>'
    nodes = "".join(f'<g class="nd" transform="rotate({k * 45}) translate(0 -112)">{node}</g>' for k in range(8))
    return f"""<svg class="ring" viewBox="-152 -152 304 304" aria-hidden="true">
<g class="outer"><circle class="ink" pathLength="1" r="136" style="--d:.0s"/><circle class="ink" pathLength="1" r="116" style="--d:.25s"/>
<path class="ink faint" pathLength="1" d="{' '.join(ticks)}" style="--d:.5s"/><circle class="dots" r="151"/></g>
<g class="inner"><polygon class="ink" pathLength="1" points="{poly(112, 4)}" style="--d:.7s"/><polygon class="ink" pathLength="1" points="{poly(112, 4, 45)}" style="--d:.9s"/>
<circle class="ink faint" pathLength="1" r="104" style="--d:1.1s"/>{nodes}</g>
</svg><div class="score" aria-hidden="true"><i></i></div>"""
