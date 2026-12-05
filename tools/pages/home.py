from common import *
from sigils import hero_circle
from pages.gatherings import gathering_entries, WHEN_JS

def home():
    invite = (f'<a class="btn join" href="{e(DISCORD)}" rel="noopener">Join us on Discord</a>'
              if DISCORD else
              '<p class="soft small">Invitations are given in Dalaran. Ask any member for a seat.</p>')
    body = f"""
<section class="hero">
<div class="seal-wrap">{hero_circle()}<div class="sigil" role="img" aria-label="The seal of the Symposion: a kylix beneath a crescent moon">{SEAL}</div></div>
<h1>The Arcane Symposion</h1>
<p class="voice">The first symposion was a drinking party where people argued about great questions until the wine ran out. Ours is much the same, with more magic and slightly less wine.</p>
{invite}
</section>
{ORN}
<section class="split">
<header><h2>Gatherings</h2><p>Symposia for the great debates, colloquia for the smaller circle. All times are server time.</p><a class="btn quiet" href="gatherings/">All gatherings</a></header>
<div class="ledger" data-upcoming data-hide-past>{gathering_entries()}</div>
</section>
<section class="split">
<header><h2>Proceedings</h2><p>What was said, argued and left unresolved.</p></header>
<div><p class="measure">After each gathering an account is written down. The accounts are collected here, so that an argument begun at one table can be taken up at the next.</p><a class="btn quiet" href="proceedings/">Read the proceedings</a></div>
</section>
<section class="split quiet-sec">
<header><h2>Works</h2></header>
<div><p class="measure soft">Treatises, maps and instruments written by members are kept in the <a href="library/">library</a>. Bring your own; there is room on the shelf.</p></div>
</section>
"""
    return page("", "The Arcane Symposion",
                "A World of Warcraft roleplay society for the arcane: open debates, quiet colloquia and long letters. All schools welcome.",
                body, WHEN_JS)



def files():
    return {"index.html": home()}
