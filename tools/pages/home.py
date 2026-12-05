from common import *
from sigils import hero_circle
from pages.gatherings import coming_block, WHEN_JS
from pages.proceedings import ACCOUNTS


def latest_account():
    """Teaser des neuesten Berichts; ACCOUNTS wird neueste zuerst geführt."""
    if not ACCOUNTS:
        return '<p class="soft">The first account is still being written.</p>'
    a = ACCOUNTS[0]
    return (f'<div class="ledger"><article class="entry"><div class="when"><span>{e(a["date"])}</span><small>The latest account</small></div>'
            f'<div><h3><a href="proceedings/{e(a["slug"])}/">{e(a["title"])}</a></h3><p>{e(a["sub"])}.</p></div></article></div>')


def home():
    body = f"""
<section class="hero">
<div class="seal-wrap">{hero_circle()}<div class="sigil" role="img" aria-label="The seal of the Symposion: a kylix beneath a crescent moon">{SEAL}</div></div>
<h1>The Arcane Symposion</h1>
<div class="origin">
<p class="voice">Before there were schools of magic, there were tables. In Zin-Azshari, long before Dalaran raised its first spire, the Highborne gathered by night to drink, to dispute, and to ask what the arcane is and whence it comes. A single question was set in the middle of the table, and no one rose until it had been turned over from every side. It is said the first such evening was held on the shore of the Well itself, and that the water listened.</p>
<p class="voice">Those halls lie beneath the sea now, and with them, very nearly, the habit of asking. The Symposion keeps the custom: one question, an open circle, and the patience to hear a voice one disagrees with. The wine has improved since. The answers have not yet been found, which is rather the point.</p>
<p class="sig">Magister Ael'tharyn Leywielder, Convener</p>
</div>
<p class="ooc hero-ooc">(( A World of Warcraft roleplay circle on WoW Forever EU, Alliance. We meet in game and talk on Discord. ))</p>
<div class="hero-btns"><a class="btn join" href="{e(DISCORD)}" rel="noopener">Join us on Discord</a><a class="btn join quiet" href="about/">Discover the Symposion</a></div>
</section>
{ORN}
<section class="split">
<header><h2>Gatherings</h2><p>Symposia for the great debates, colloquia for the smaller circle.</p></header>
<div>{coming_block(limit=2)}<p class="more"><a href="gatherings/">All gatherings</a></p></div>
</section>
<section class="split">
<header><h2>Proceedings</h2><p>What was said, argued and left unresolved.</p></header>
<div>{latest_account()}<p class="more"><a href="proceedings/">All proceedings</a></p></div>
</section>
<section class="asides">
<p><span class="lead">Now underway:</span> <a href="rheography/">the Leyline Rheography Project</a>. Ael'tharyn is charting where the ley lines run, and every reading brought in moves the estimate.</p>
<p>Treatises and instruments are kept in the <a href="library/">library</a>. Bring your own; there is room on the shelf.</p>
</section>
"""
    return page("", "The Arcane Symposion",
                "A World of Warcraft roleplay circle on WoW Forever EU (Alliance): open debates on magic, small colloquia, and an account of every evening.",
                body, WHEN_JS, css="home")


def files():
    return {"index.html": home()}
