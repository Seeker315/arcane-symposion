from common import *

# Newest first. The home page takes the first entry as its teaser; entries with
# draft=True are still to be read by the author before merge.
ACCOUNTS = [
    dict(slug="colloquium-i", title="A Writing of Currents",
         sub="An account of the first colloquium, on the Leyline Rheography Project, held in Dalaran and hosted by the Silver Covenant",
         date="4 December 2026", iso="2026-12-04", kind="Colloquium I",
         place="Dalaran", draft=True,
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself · prose written with Claude",
         body="""
<p class="voice">A colloquium is where we work rather than argue: fewer voices, a closer table, and one piece of work laid out in the middle of it. This time the work was mine, and I came with one question.</p>
<dl class="facts"><dt>The question</dt><dd>Can the ley lines be worked out, rather than only found?</dd><dt>Who came</dt><dd>A smaller circle, by invitation, as guests of the Silver Covenant.</dd></dl>
<p>Our thanks go first to the Silver Covenant and to the Lord-Steward Leothen Rivel'ara, who made us their guests with every privilege that comes with it, and told me there was no need to leave the house extra tidy.</p>
<p>One latecomer, trailing a little dust from his robes, hoped he was not stealing anyone's chair. He took the last one anyway.</p>
<h2>What I laid on the table</h2>
<p>Magic that has been worked does not vanish. It flows, like water, along paths already worn, and where enough of it gathers, a ley line forms. If that holds, the lines are not scattered at random, and they can be worked out. I call that rheography: a writing of currents. The lines are certain. My knowledge of them is not.</p>
<p>I showed how I picture it. Close to the Sunwell, Dalaran, Karazhan and the Maelstrom, my estimate is sharp; the further away, the vaguer it gets, and Kalimdor I can barely make out at all. I have walked Elwynn and Duskwood myself. Three readings fell where I expected them, one at the foot of the Tower of Azora. One did not, and that one is the more interesting: when a reading and the estimate disagree, the estimate gives way.</p>
<h2>What was argued</h2>
<dl class="argued">
<dt>Measure or estimate</dt><dd>Why not simply measure the lines instead of estimating them? That is exactly why we were there. Measuring them all alone would take me a millennium, and the circumstances ask for something quicker.</dd>
<dt>Spell or slope</dt><dd>I was asked, politely and precisely, whether the lines are formed by spent spells or whether spells only feed currents already there. Neither quite, and I had spoken loosely. The spent spell was a figure, not the source. The lines run where the Weave itself folds, and that is older than any caster. What we cast follows the slope, as rain finds the riverbed. What I mean by the Weave was the next question, and it deserves more than the end of an evening.</dd>
<dt>Other fountains of power</dt><dd>The Kirin Tor keep a map of further fountains of power, the Lord-Steward told us: one in Gilneas, in the Blackwald near the capital, another in the Hinterlands, in Highborne ruins where the great tree stands. Are these where ley lines surface, and what of fountains that do not seem arcane at first? He asked twice, and his question still stands.</dd>
<dt>Towers, rings and groves</dt><dd>One asked whether the Mages' Guild might send me the places of other mage towers. The Tower of Ilgalar in Redridge is already marked. The Tower of Althalaxx in Darkshore, where the Dark Strand has been working magic for some time, was named as the next place for a reading. Then came a Highborne ring in Duskwood, the Twilight Grove with its gate to the Emerald Dream, and the Grove of the Ancients. How the Dream might bend an arcane reading, I cannot yet say. My answer to all of them: write them down. If they do not fit, we have lost nothing. If they do, we have gained a great deal.</dd>
<dt>Lines and the living</dt><dd>Do the lines affect creatures, and should we gather that too? I believe they do. Another held that no one in their right mind could doubt it, and that the evidence goes back to the ancients.</dd>
</dl>
<h2>What I asked</h2>
<p>Mapping the ley lines is a task better not done alone. I asked those present to note the lines they cross on their journeys, and also ruins that seem promising, and herbs and ores known to grow where the current is strong. The readings gathered so far, and how to send one, are kept under <a href="../../rheography/">Rheography</a>.</p>
<h2>What follows</h2>
<p>I proposed that what we gather be kept in Dalaran, open to the members of the colloquium. The Magi of Dalaran will keep the records, the Lord-Steward said, and the Covenant beside them. It was also proposed that the colloquium decide who may consult them before the first readings come in. The exact readings are sealed, and the phrase that opens them was given to those at the table.</p>
<p class="voice">The lines were there before any of us. The least we can do is write down where.</p>
"""),
    dict(slug="symposion-i", title="Forty Voices, One Question",
         sub="An account of the first Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="27 November 2026", iso="2026-11-27", kind="Symposion I",
         place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself · prose written with Claude",
         body="""
<p class="voice">Forty voices, one question, and no agreement, which was rather the point. More than twenty stood in the circle at once, which the Sanctum had not seen in some time.</p>
<dl class="facts"><dt>The question</dt><dd>What is arcane magic?</dd><dt>Who came</dt><dd>Magi and priests, scholars and the curious, elves and those who are not.</dd></dl>
<h2>What was argued</h2>
<dl class="argued">
<dt>Feeling or intellect</dt><dd>One voice held that only the intellect can govern the art. Another answered that whoever forgets feeling forgets himself. A third wanted both, talent and understanding. This one deserves its own evening, and will have it.</dd>
<dt>Gift or cage</dt><dd>We ended up at the Well of Eternity, as one does. If the arcane is a gift, the Highborne erred in how they received it; if a cage, in how they broke out. Perhaps both. My ancestors would have disagreed with all of this, at length.</dd>
<dt>Light and arcane</dt><dd>Is a ward of the Light the same thing as a ward drawn from the ley lines? One held the Light to be a gift and the spell a work of faith. I suggested three differences: who receives the gift, where the power comes from, and what the caster trusts in.</dd>
<dt>Arcane or elemental</dt><dd>When a trogg throws fire, what exactly is he doing? Nobody wanted to call troggs magi. Nobody could quite say why not.</dd>
<dt>Cause and effect</dt><dd>If the arcane leads from cause to effect without the steps between, does it skip them or only hide them? We did not decide.</dd>
<dt>Responsibility</dt><dd>Fire warms or burns, and the fire does not choose. The same was said of a knife and the hand that holds it. Laws stand between the gift and its misuse, and the scholar's hunger presses against them.</dd>
<dt>Who is chosen</dt><dd>Is the gift of magic any different from a gift for the sword, the pen, the hammer, the needle or the pail?</dd>
<dt>Found or made</dt><dd>Is the arcane in the world before we work it, or does it arise anew each time?</dd>
</dl>
<h2>Later in the evening: mana</h2>
<p>Once the circle had grown smaller, we turned to mana. Is it nourishment, conductance, fuel or focus? Each had its defender. We spoke of manastone and soulstone as vessels, and whether there could be such a thing as an arcane soulstone. One proposed an experiment: conjure water at the coast and on a mountain, and compare. I look forward to the results, and to learning who volunteers.</p>
<h2>What follows</h2>
<p>Those who attended were to choose the question and the place of the next gathering. On the place, they were overwhelmingly in favour of Dalaran. Dalaran had its turn a week later, at the smaller table of the <a href="../colloquium-i/">first colloquium</a>; the second symposion was set in the Wizard's Sanctum once more. Every gathering now takes up one question, and anyone is welcome, to argue or to listen.</p>
<p class="voice">We reached no conclusion, nor did we look for one. If we ever agree on everything, either we have found the truth or we have stopped looking, and I know which is more likely.</p>
"""),
]


def proceedings():
    items = "\n".join(
        f'<article class="entry"><div class="when"><time datetime="{a["iso"]}">{e(a["date"])}</time><small>{e(a["kind"])}</small></div>'
        f'<div><h3><a href="{a["slug"]}/">{e(a["title"])}</a></h3><p class="place">{e(a["place"])}</p><p>{e(a["sub"])}.</p></div></article>'
        for a in ACCOUNTS)
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Proceedings</h1>
<p class="voice">After each gathering, one of us writes down what was argued and what was left open. Nothing here is settled, and the next table is free to take any of it up again.</p></section>
{ORN}
<section class="measure record">
<div class="ledger">{items}</div>
</section>
"""
    return page("proceedings/", "Proceedings", "Accounts of the gatherings of the Arcane Symposion.", body, css="proceedings")


def account(a):
    draft = "<!-- DRAFT: to be read by the author before merge -->\n" if a.get("draft") else ""
    body = f"""{draft}
<article class="account">
<header class="hero" style="padding-bottom:0"><h1>{e(a["title"])}</h1>
<p class="voice">{e(a["sub"])}</p>
<p class="meta"><time datetime="{a["iso"]}">{e(a["date"])}</time> · {e(a["place"])}</p></header>
{ORN}
<div class="measure prose">{a["body"]}
<p class="sign">{e(a["author"])}</p>
<p class="ooc">(( {e(a["credit"])} ))</p>
<nav class="back" aria-label="Further"><a class="btn quiet" href="../">All proceedings</a> <a class="btn quiet" href="../../gatherings/">Gatherings</a></nav></div>
</article>
"""
    return page(f"proceedings/{a['slug']}/", a["title"], a["sub"], body, css="proceedings")


def files():
    out = {"proceedings/index.html": proceedings()}
    for a in ACCOUNTS:
        out[f"proceedings/{a['slug']}/index.html"] = account(a)
    return out
