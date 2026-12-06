#!/usr/bin/env python3
"""Link-Vorschauen der Berichte nach assets/og/<slug>.jpg. Aufruf: python3 tools/og_accounts.py (braucht Playwright)."""
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from pages.proceedings import ACCOUNTS
out = ROOT / "assets" / "og"; out.mkdir(exist_ok=True)
items = []
for a in ACCOUNTS:
    if not a.get("image") or not a.get("og_q"):
        continue
    h1, _, t2 = a["title"].partition(": ")
    items.append(dict(img=str(ROOT / "tools" / "pano-src" / f'{a["image"]["name"]}.webp'), pos=a["image"].get("og_pos", "60% 50%"),
                      date=a["date"], h1=h1, t2=t2, q=a["og_q"], out=str(out / f'{a["slug"]}.jpg')))
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(items, f)
subprocess.run(["node", str(ROOT / "tools" / "og" / "accounts.js"), f.name], check=True, cwd="/tmp")
print("\n".join(i["out"] for i in items))
