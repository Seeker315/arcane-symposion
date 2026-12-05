"""Zauberkreis ums Siegel (Startseite). Das Schriftband ist echte Hausschrift: fünf Zauberformeln,
vom Leywielder-Tablett gesetzt und von tools/score.py rings um den Kreis gelegt (assets/score/ring.png, als Maske; Farbe aus --ink-ring).
Zwei schlichte Kreise fassen es ein. Keine plain hand, keine erfundenen Zeichen."""


def hero_circle():
    return """<svg class="ring" viewBox="-152 -152 304 304" aria-hidden="true">
<circle class="ink" pathLength="1" r="147" style="--d:0s"/><circle class="ink faint" pathLength="1" r="99" style="--d:.3s"/>
</svg><div class="score" aria-hidden="true"><i></i></div>"""
