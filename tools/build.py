#!/usr/bin/env python3
"""Baut die Seiten des Arcane Symposion.
Aufruf: python3 tools/build.py  (die Bilder der Hausschrift: python3 tools/score.py)
Gemeinsames (Kopf, Menü, Fuß) in tools/common.py, jede Seite in tools/pages/<name>.py."""
from common import ROOT
from pages import home, gatherings, proceedings, rheography, library, about

PAGES = [home, gatherings, proceedings, rheography, library, about]


def main():
    files = {}
    for mod in PAGES:
        files.update(mod.files())
    for rel, txt in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
    print("\n".join(files))


if __name__ == "__main__":
    main()
