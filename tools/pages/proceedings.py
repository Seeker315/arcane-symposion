from common import *

ACCOUNTS = [
    dict(slug="symposion-i", title="Forty Voices, One Question",
         sub="An account of the first Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="27 November", author="Magister Ael'tharyn Leywielder",
         credit="Account by Aeltharyn Leywielder, drawn from the evening itself · prose written with Claude",
         body="""
<p class="voice">We brought together many perspectives and many questions, and we mean to answer them one after another. Some forty came or spoke over the evening, and more than twenty stood in the circle at once.</p>
<dl class="facts"><dt>The question</dt><dd>What is arcane magic?</dd><dt>Who came</dt><dd>Magi and priests, scholars and the curious, elves and those who are not.</dd></dl>
<h2>What was argued</h2>
<dl class="argued">
<dt>Feeling or intellect</dt><dd>One voice held that only the intellect can govern the art. Another answered that whoever forgets feeling forgets himself. A third wanted both, talent and understanding. This one deserves its own evening, and will have it.</dd>
<dt>Gift or cage</dt><dd>We ended up at the Well of Eternity, as one does. If the arcane is a gift, the Highborne erred in how they received it; if a cage, in how they broke out. Perhaps both. My ancestors would have disagreed with all of this, at length.</dd>
<dt>Light and arcane</dt><dd>Is a ward of the Light the same thing as a ward drawn from the ley lines? One held the Light to be a gift and the spell a work of faith. As the difference, I proposed the gift of the one who works, the source, and the trust placed in the working.</dd>
<dt>Arcane or elemental</dt><dd>When a trogg throws fire, what exactly is he doing? Nobody wanted to call troggs magi. Nobody could quite say why not.</dd>
<dt>Cause and effect</dt><dd>If the arcane leads from cause to effect without the steps between, does it skip them or only hide them? We did not decide.</dd>
<dt>Responsibility</dt><dd>Fire warms or burns, and the fire does not choose. The same was said of a knife and the hand that holds it. Laws stand between the gift and its misuse, and the scholar's hunger presses against them.</dd>
<dt>Who is chosen</dt><dd>Is the gift of magic any different from a gift for the sword, the pen, the hammer, the needle or the pail?</dd>
<dt>Found or made</dt><dd>Is the arcane in the world before we work it, or does it arise anew each time?</dd>
</dl>
<h2>Later in the evening: mana</h2>
<p>Once the circle had grown smaller, we turned to mana. Is it nourishment, conductance, fuel or focus? Each had its defender. We spoke of manastone and soulstone as vessels, and whether there could be such a thing as an arcane soulstone. One proposed an experiment: conjure water at the coast and on a mountain, and compare. I look forward to the results, and to learning who volunteers.</p>
<h2>What follows</h2>
<p>Those who attended choose the question and the place of the next gathering; on the place, they were overwhelmingly in favour of Dalaran. From now on, every gathering takes up one question. Anyone is welcome, to argue or to listen.</p>
<p class="voice">We reached no conclusion, nor did we look for one. If we ever agree on everything, either we have found the truth or we have stopped looking, and I know which is more likely.</p>
"""),
]


def proceedings():
    items = "".join(
        f'<a class="inst" href="{a["slug"]}/"><div><h3>{e(a["title"])}</h3><p>{e(a["sub"])}. {e(a["date"])}.</p></div><span class="go">Read</span></a>'
        for a in ACCOUNTS)
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Proceedings</h1>
<p class="voice">What was said, argued and left unresolved, written down after each evening.</p></section>
{ORN}
<section class="split">
<header><h2>The record</h2><p>Newest first.</p></header>
<div class="instruments">{items}</div>
</section>
"""
    return page("proceedings/", "Proceedings", "Accounts of the gatherings of the Arcane Symposion.", body)


def account(a):
    body = f"""
<article class="account">
<header class="hero" style="padding-bottom:0"><h1>{e(a["title"])}</h1>
<p class="voice">{e(a["sub"])}</p></header>
{ORN}
<div class="measure prose">{a["body"]}
<p class="sign">{e(a["author"])}</p>
<p class="ooc">(( {e(a["credit"])} ))</p>
<p><a class="btn quiet" href="../">All proceedings</a></p></div>
</article>
"""
    return page(f"proceedings/{a['slug']}/", a["title"], a["sub"], body)


def files():
    out = {"proceedings/index.html": proceedings()}
    for a in ACCOUNTS:
        out[f"proceedings/{a['slug']}/index.html"] = account(a)
    return out
