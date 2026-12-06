from common import *
from sigils import hero_circle
from pages.gatherings import coming_block, WHEN_JS
from pages.proceedings import ACCOUNTS


def latest_account():
    """Die drei neuesten Berichte; ACCOUNTS wird neueste zuerst geführt."""
    if not ACCOUNTS:
        return '<p class="soft">The first account is still being written.</p>'
    return '<div class="ledger">' + "".join(
        f'<article class="entry"><div class="when"><span>{e(a["date"])}</span><small>{e(a["kind"])}</small></div>'
        f'<div><h3><a href="proceedings/{e(a["slug"])}/">{e(a["title"])}</a></h3><p>{e(a["sub"])}.</p></div></article>'
        for a in ACCOUNTS[:3]) + '</div>'


def home():
    body = f"""
<section class="hero">
<div class="seal-wrap">{hero_circle()}<div class="sigil" role="img" aria-label="The seal of the Symposion: a kylix beneath a crescent moon">{SEAL}</div></div>
<h1>The Arcane Symposion</h1>
<div class="origin">
<p class="voice">Before there were schools of magic, there were tables. In Zin-Azshari the Highborne gathered by night to drink, to dispute, and to ask what the arcane is and whence it comes, and no one rose until the question had been turned over from every side. Those halls lie beneath the sea now. The Symposion keeps the custom: one question, an open circle, and the patience to hear a voice one disagrees with. The answers have not yet been found, which is rather&nbsp;the&nbsp;point.</p>
<p class="voice invite">We encourage the exchange of many views, and invite every lawful practitioner of the Alliance to take a seat.</p>
<p class="sig">Magister Ael'tharyn Leywielder, Convener</p>
</div>
<p class="ooc hero-ooc">A World of Warcraft roleplay circle on WoW Forever EU, Alliance. Not a guild: an open community across guilds, and you keep your own. We meet in game and talk on Discord.</p>
<div class="hero-btns"><a class="btn join" href="{e(DISCORD)}" rel="noopener">Join us on Discord</a><a class="btn join quiet" href="about/">Discover the Symposion</a></div>
</section>
{pano("symposion-i-circle", "Some twenty figures in robes stand in a wide circle on the stone floor of the Wizard's Sanctum, before a swirling green portal, while one speaker stands in the light at its centre.", 'The first Arcane Symposion, Wizard\'s Sanctum, Stormwind, 27 November 2026. <a href="proceedings/symposion-i/">Read the account</a>', pos="40% 50%")}
<section class="split">
<header><h2>Gatherings</h2><p>Symposia for the great debates, colloquia for the smaller circle.</p></header>
<div>{coming_block(limit=2)}<p class="more"><a href="gatherings/">All gatherings</a></p></div>
</section>
<section class="split">
<header><h2>Proceedings</h2><p>What was said, argued and left unresolved.</p></header>
<div>{latest_account()}<p class="more"><a href="proceedings/">All proceedings</a></p></div>
</section>
<section class="split">
<header><h2>Rheography</h2><p>Where the ley lines run, and how we come to know it.</p></header>
<div><div class="ledger"><article class="entry"><div class="when"><span>Underway</span><small>Presented at Colloquium I</small></div>
<div><h3><a href="rheography/">The Leyline Rheography Project</a></h3><p>Magister Ael'tharyn Leywielder is charting the courses of the ley lines. Every reading brought in moves the estimate, and anyone may bring one.</p></div></article></div>
<p class="more"><a href="rheography/">To the project</a></p></div>
</section>
<section class="asides">
<p>Treatises and instruments are kept in the <a href="library/">library</a>. Bring your own; there is room on the shelf.</p>
</section>
"""
    return page("", "The Arcane Symposion",
                "A World of Warcraft roleplay circle on WoW Forever EU (Alliance): open debates on magic, small colloquia, and an account of every evening.",
                body, WHEN_JS, css="home")


def files():
    return {"index.html": home()}
