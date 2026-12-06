"""Gemeinsame Teile aller Seiten: Kopf, Menü, Fuß, Hilfen.
Jede Seite liegt in tools/pages/<name>.py und liefert files() -> {pfad: html}.
Seitenspezifisches CSS gehört nach assets/pages/<name>.css (page(..., css="<name>"))."""
import hashlib, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def v(rel):
    """Cache-Schutz: kurzer Inhalts-Hash als ?v= an Asset-Pfaden."""
    f = ROOT / rel
    return hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else "0"

DISCORD = "https://discord.gg/AWpTPvu4r5"
AELT = "https://seeker315.github.io/aeltharyn"
DRIVE_GT = "https://drive.google.com/file/d/1OaZ_FRNrJwYB1bRKFwbzDlx5xZFZvl07/view"
DRIVE_SS = "https://drive.google.com/file/d/1B_tLDK62ZnaPobY9Mwptr5u-EirUbgNt/view"

NAV = [("gatherings/", "Gatherings"), ("about/", "About")]
MORE = [("proceedings/", "Proceedings"), ("rheography/", "Rheography"), ("library/", "Library"), ("craft/", "On Craft")]
FOOTER = [NAV[0]] + MORE + [NAV[1], ("about/#rules", "Rules"), ("about/#contact", "Contact")]

SEAL = '<svg aria-hidden="true" viewBox="6 4 88 84"><defs><mask id="m"><rect width="100" height="100" fill="#fff"/><circle cx="50" cy="13" r="12.4" fill="#000"/></mask></defs><circle fill="#dbe3f7" cx="50" cy="20" r="14.5" mask="url(#m)"/><g class="bowl" fill="#b49cff"><path d="M21,47.5 H79 C77.5,59 65.5,67 50,67 C34.5,67 22.5,59 21,47.5 Z"/><path d="M46.6,66 H53.4 L52.4,77 H47.6 Z"/><path d="M36,84 C38,78.5 44,76.5 50,76.5 C56,76.5 62,78.5 64,84 Z"/></g><g class="bowl-h" fill="none" stroke="#b49cff" stroke-width="2.8" stroke-linecap="round"><path d="M24.5,53 C15,55.5 9,51 10.5,45.5 C11.8,41 17.5,41 18.2,45.2"/><path d="M75.5,53 C85,55.5 91,51 89.5,45.5 C88.2,41 82.5,41 81.8,45.2"/></g></svg>'

ORN = '<div class="orn" aria-hidden="true"><i></i></div>'
e = html.escape


MORE_JS = """<script>(()=>{const d=document.querySelector('nav .more details');if(!d)return;
document.addEventListener('click',ev=>{if(d.open&&!d.contains(ev.target))d.open=false});
d.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&d.open){d.open=false;d.querySelector('summary').focus()}});
d.addEventListener('focusout',ev=>{const r=ev.relatedTarget;if(d.open&&r&&!d.contains(r))d.open=false});})();
(()=>{const t=document.querySelector('.top');if(!t)return;let on=false;const f=()=>{const y=scrollY;if(!on&&y>24)on=true;else if(on&&y<4)on=false;t.classList.toggle('stuck',on)};f();addEventListener('scroll',f,{passive:true})})();</script>"""


def header(up, slug):
    """Kopf mit Siegel und Menü, für jede Seite gleich (auch die Rheography-Seiten)."""
    cur = lambda h: " aria-current=page" if slug.startswith(h) else ""
    nav = "".join(f'<li><a href="{up}{h}"{cur(h)}>{l}</a></li>' for h, l in NAV)
    in_more = any(slug.startswith(h) for h, _ in MORE)
    more = "".join(f'<li><a href="{up}{h}"{cur(h)}>{l}</a></li>' for h, l in MORE)
    nav += (f'<li class="more"><details><summary{" class=cur" if in_more else ""}>More<i aria-hidden="true"></i></summary>'
            f'<ul class="drop">{more}</ul></details></li>')
    return (f'<header class="top">\n<a class="mark" href="{up}">{SEAL.replace("<svg ", '<svg width="30" height="30" ', 1)}The Arcane Symposion</a>\n'
            f'<nav aria-label="Main"><ul><li><a class="navjoin" href="{e(DISCORD)}" rel="noopener">Join Discord</a></li>{nav}</ul></nav>\n</header>')


AI_LINE = "AI makes the Symposion possible. It is run by one volunteer with a full time job, and the tools take on the building so that the free hours go into the roleplay."

# Banner beim ersten Besuch: fährt unten herein, "Understood" merkt sich der Browser (localStorage, kein Cookie).
AI_BANNER_JS = """<script>(()=>{const b=document.getElementById('ai-banner');if(!b)return;let seen=false;
try{seen=localStorage.getItem('ai-note-seen')==='1'}catch(_){}if(seen)return;b.hidden=false;
setTimeout(()=>b.classList.add('in'),700);b.querySelector('button').addEventListener('click',()=>{
try{localStorage.setItem('ai-note-seen','1')}catch(_){}b.classList.remove('in');setTimeout(()=>b.hidden=true,500)})})();</script>"""


def ai_note(up, cls):
    """KI-Hinweis, gut sichtbar: im Fuß jeder Seite und oben auf der Rheography-Seite."""
    return f'<p class="ai-note {cls}">{e(AI_LINE)} <a href="{up}craft/#ai">How we use it</a></p>'


def ai_banner(up):
    return (f'<aside class="ai-banner" id="ai-banner" aria-label="Use of AI" hidden><p>{e(AI_LINE)}</p>'
            f'<div class="ai-acts"><a href="{up}craft/#ai">How we use it</a><button type="button">Understood</button></div></aside>\n'
            + AI_BANNER_JS)


def footer(up, cls=""):
    """Fuß mit Seitenverzeichnis, für jede Seite gleich (auch die Rheography-Seiten, dort mit class sitefoot)."""
    foot = "".join(f'<a href="{up}{h}">{l}</a>' for h, l in FOOTER)
    c = f' class="{cls}"' if cls else ""
    return (f'<footer{c}>\n{ai_note(up, "ai-foot")}\n<nav class="footnav" aria-label="Footer">{foot}</nav>\n'
            '<div class="line"><span>The Arcane Symposion ·</span> <span>WoW Forever EU ·</span> <span>Alliance</span></div>\n'
            '<div><i>A fan work, not affiliated with Blizzard Entertainment.</i></div>\n</footer>\n'
            + ai_banner(up))


SITE = "https://arcane-symposion.org"
OG_INVITE = ("An open circle for arcane debate on WoW Forever EU. "
             "Every lawful practitioner of the Alliance is invited to take a seat.")


def page(slug, title, desc, body, script="", css=None, og=None):
    """og: eigene Link-Vorschau, dict mit image (Pfad unter assets/), alt und desc; sonst die der Startseite."""
    og = og or {}
    og_img = og.get("image", "assets/og.jpg")
    og_alt = og.get("alt", "The Arcane Symposion: an open circle for arcane debate on WoW Forever EU, Alliance.")
    og_desc = og.get("desc", OG_INVITE if not slug else desc)
    depth = slug.count("/")
    up = "../" * depth
    css_link = f'\n<link rel="stylesheet" href="{up}assets/pages/{css}.css?v={v(f"assets/pages/{css}.css")}">' if css else ""
    full = "The Arcane Symposion" if not slug else f"{title} · The Arcane Symposion"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(og_desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Arcane Symposion">
<meta property="og:url" content="{SITE}/{slug}">
<meta property="og:image" content="{SITE}/{og_img}?v={v(og_img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#030307">
<link rel="icon" href="{up}favicon.svg?v={v("favicon.svg")}" type="image/svg+xml">
<link rel="icon" href="{up}favicon-32.png?v={v("favicon-32.png")}" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/Cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css?v={v("assets/site.css")}">
<link rel="stylesheet" href="{up}assets/header.css?v={v("assets/header.css")}">{css_link}
</head>
<body data-page="{slug.strip("/").split("/")[0] or "home"}">
<div class="walls" aria-hidden="true"></div>
<canvas class="motes" aria-hidden="true"></canvas>
{header(up, slug)}
<main>
{body}
</main>
{footer(up)}
{script}
{MORE_JS}
<script src="{up}assets/arcane.js?v={v("assets/arcane.js")}" defer></script>
<script src="{up}assets/sound.js?v={v("assets/sound.js")}" defer></script>
</body>
</html>
"""



PANO_W = [800, 1400, 2200]


def pano(name, alt, caption="", up="", pos="50% 50%", cls="", size=(5120, 1440), eager=False):
    """Ingame-Panorama (assets/img/<name>-<w>.webp, aus tools/pano.py). Am Handy zugeschnitten auf pos."""
    src = ", ".join(f"{up}assets/img/{name}-{w}.webp {w}w" for w in PANO_W)
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="pano{" " + cls if cls else ""}"><div class="frame">'
            f'<img src="{up}assets/img/{name}-1400.webp" srcset="{src}" sizes="(min-width:1200px) 1160px, 100vw" '
            f'width="{size[0]}" height="{size[1]}" loading="{"eager" if eager else "lazy"}" decoding="async" alt="{e(alt)}" style="object-position:{pos}">'
            f'</div>{cap}</figure>')
