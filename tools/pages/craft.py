from common import *

DESC = "On Craft and Its Tools: how the Arcane Symposion treats its members' work, the fair use of AI, and the art of others."

POINTS = [
    ("Your own work.", "Text, theory and setting of a work are its author's own. Where tools helped with prose, layout or illustration, the work says so in its credits."),
    ("Fair use of AI.", "AI tools may be used, and used fairly. Authors answer for everything their work contains and for its quality. Generated output is held to the same standard as anything written by hand."),
    ("Other people's art.", "The art of others may not be used with AI tools, whether as material or as a model, without the artist's permission."),
    ("This site.", "This website and its animations were coded by Claude, an AI model, and approved by the Convener."),
]


def craft():
    pts = "".join(f"<li><b>{e(t)}</b> {e(x)}</li>" for t, x in POINTS)
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>On Craft and Its Tools</h1></section>
{ORN}
<section class="split">
<header><h2>What holds</h2><p>For every work shown in the Symposion's name.</p></header>
<div class="measure">
<p class="ooc">The Symposion encourages its members to make things: treatises, letters, maps, instruments, scenes. How a work is made is first of all the maker's affair. A few things hold for everyone.</p>
<ul class="points ooc-points">{pts}</ul>
<p class="ooc">The Symposion holds to transparency and conversation rather than bans. Questions go to <a href="../about/#contact">the Convener</a>.</p>
</div>
</section>
"""
    return page("craft/", "On Craft and Its Tools", DESC, body, css="craft")


def files():
    return {"craft/index.html": craft()}
