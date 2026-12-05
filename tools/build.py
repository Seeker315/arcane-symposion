#!/usr/bin/env python3
"""Baut die Seiten des Arcane Symposion.
Aufruf: python3 tools/build.py
Gemeinsames (Kopf, Menü, Fuß) in tools/common.py, jede Seite in tools/pages/<name>.py."""
from common import ROOT
from sigils import inscription_tile
from pages import home, gatherings, proceedings, rheography, library, about

PAGES = [home, gatherings, proceedings, rheography, library, about]


def main():
    files = {}
    for mod in PAGES:
        files.update(mod.files())
    files["assets/inscription.svg"] = inscription_tile()
    for rel, txt in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
    print("\n".join(files))


if __name__ == "__main__":
    main()
