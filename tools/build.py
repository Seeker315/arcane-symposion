#!/usr/bin/env python3
"""Baut die Seiten des Arcane Symposion.
Aufruf: python3 tools/build.py  (die Bilder der Hausschrift: python3 tools/score.py)
Gemeinsames (Kopf, Menü, Fuß) in tools/common.py, jede Seite in tools/pages/<name>.py."""
import re
from common import ROOT, header, footer, v, MORE_JS
from pages import home, gatherings, proceedings, rheography, library, about, craft

PAGES = [home, gatherings, proceedings, rheography, library, about, craft]


# Die Rheography-Seiten sind feste Kopien (Projektion, Board, Register). Sie bekommen denselben Kopf wie
# alle anderen Seiten: der Block zwischen <!--top--> und <!--/top--> wird bei jedem Bau neu geschrieben.
STATIC = ["rheography/projection/", "rheography/board/", "rheography/board/siegel/"]


def static_header(slug):
    p = ROOT / slug / "index.html"
    s = p.read_text(encoding="utf-8")
    up = "../" * slug.count("/")
    # Nach den eigenen Stilen der Seite: Kopf und das Kleid der Website (Farben, Schriften, Knöpfe, OOC, Fuß)
    css = (f'<!--topcss--><link rel="stylesheet" href="{up}assets/header.css?v={v("assets/header.css")}">'
           f'<link rel="stylesheet" href="{up}assets/rheography-pages.css?v={v("assets/rheography-pages.css")}"><!--/topcss-->')
    top = f"<!--top-->{header(up, slug)}\n{MORE_JS}<!--/top-->"
    s = re.sub(r'<header class="sitebar">.*?</header>', lambda m: top, s, flags=re.S)
    s = re.sub(r"<!--top-->.*?<!--/top-->", lambda m: top, s, flags=re.S)
    if "<!--topcss-->" in s:
        s = re.sub(r"<!--topcss-->.*?<!--/topcss-->", lambda m: css, s, flags=re.S)
    else:
        s = s.replace("</head>", css + "\n</head>", 1)
    s = re.sub(r"<!--foot-->.*?<!--/foot-->", lambda m: f"<!--foot-->{footer(up, 'sitefoot')}<!--/foot-->", s, flags=re.S)
    s = re.sub(r'assets/sound\.js\?v=[0-9a-f]+', f'assets/sound.js?v={v("assets/sound.js")}', s)
    p.write_text(s, encoding="utf-8")
    return slug + "index.html"


def main():
    files = {}
    for mod in PAGES:
        files.update(mod.files())
    for rel, txt in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
    out = list(files) + [static_header(sl) for sl in STATIC]
    print("\n".join(out))


if __name__ == "__main__":
    main()
