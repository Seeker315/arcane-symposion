from common import *

# Newest first. The home page takes the first entry as its teaser; entries with
# draft=True are still to be read by the author before merge.
ACCOUNTS = [
    dict(slug="colloquium-i", title="Colloquium I: A Writing of Currents",
         sub="An account of the first colloquium, on the Leyline Rheography Project, held in Dalaran as guests of the Silver Covenant",
         date="4 December 2026", iso="2026-12-04", kind="Colloquium I",
         place="Dalaran",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">A symposion is for arguing; a colloquium is for work. Fewer voices, a closer table, and one piece of work laid out in the middle of it. This time it was the Convener's own, the Leyline Rheography Project, brought to the table with one question.</p>
<dl class="facts"><dt>The question</dt><dd>May the ley lines be known before they are found?</dd><dt>Who came</dt><dd>A smaller circle by invitation, magi and scholars, as guests of the Silver Covenant.</dd></dl>
<p>Our thanks go first to the Silver Covenant and to Lord-Steward Leothen Rivel'ara, who received us as guests with every privilege of the house and assured us there was no need to be extra tidy. One latecomer asked whether he was taking someone's chair. He was, and took it anyway.</p>
<h2>I. What was laid on the table</h2>
<ul class="points">
<li><b>The thesis, as put forward by the Convener.</b> Magic that has been worked does not vanish. It flows like water along paths already worn, and where enough of it gathers, a ley line forms. If that holds, the lines are not scattered at random and can be worked out. The Convener calls this rheography: a writing of currents. The lines, the thesis holds, are certain; the knowledge of them is not.</li>
<li><b>The projection.</b> Near the Sunwell, Dalaran, Karazhan and the Maelstrom the estimate is sharp; further away it grows vague, and Kalimdor can barely be made out at all.</li>
<li><b>The first readings.</b> The Convener walked Elwynn and Duskwood in person. Three readings fell where they were expected, one at the foot of the Tower of Azora. One did not, and that one is the more interesting: where a reading and the estimate disagree, the estimate gives way.</li>
</ul>
<h2>II. What was asked</h2>
<ul class="points">
<li><b>Measure or estimate.</b> Why not simply measure the lines? Because measuring them all alone would take a thousand years, and the times do not grant so long.</li>
<li><b>Spell or slope.</b> Are the lines made by spent spells, or do spells only feed currents already there? Neither quite, and the Convener conceded having spoken loosely. On the Convener's account, the lines run where the Weave itself is folded, which is older than any caster, and what is cast follows the slope, as rain finds the riverbed.</li>
<li><b>Other fountains of power.</b> The Lord-Steward told us the Kirin Tor keep a map of further fountains: one in the Blackwald of Gilneas, another among Highborne ruins in the Hinterlands. Do they mark where ley lines surface, and what of fountains that do not seem arcane at first? He asked twice. The question still stands.</li>
<li><b>Towers, rings and groves.</b> The Tower of Ilgalar in Redridge is already marked. The Tower of Althalaxx in Darkshore was named for a reading to come, as were a Highborne ring in Duskwood, the Twilight Grove and the Grove of the Ancients. Near a grove a strange reading is expected: a pull with no slope to show for it. The answer to all of them: write them down. If they do not fit, we have lost nothing. If they do, we have gained a great deal.</li>
<li><b>Lines and the living.</b> Do the lines act on living creatures? The Convener believes they do. Another held that no one in their right mind could doubt it.</li>
</ul>
<h2>III. Later in the evening: the Weave</h2>
<p>From the groves we came to the druids, and from there to what the Convener means by the Weave.</p>
<ul class="points">
<li><b>Druids.</b> Is their magic arcane at all? Most of the table thought not, or not wholly, though separate forces can still intertwine. The Convener's own brother chose that path over the arcane, so the Convener is not neutral. This one deserves its own evening.</li>
<li><b>The Weave, as proposed by Magister Ael'tharyn Leywielder.</b> The proposal runs thus: everything can be otherwise than it is, and the conditions it might be in lie near or far from each other, ice near water, fire far from it. The art makes nothing; it moves a thing from one condition to another and pays for the distance. If so, that would be why water is cheap to conjure in a storm and dear in a desert.</li>
<li><b>Elementals.</b> How would this account for beings made wholly of arcane? The Convener's guess: where the Weave is drawn very taut, the tension can hold a shape, as a pulled string holds a note. A lorekeeper at the table said it better: the arcane seeks to order itself, but without guidance its order is messy. A ley line is the arcane ordering itself well; an elemental is the same urge with nothing to follow; and we are the guidance.</li>
<li><b>Chaos or order.</b> One called the arcane chaos and pointed to the Sundering. Volatile, yes, the Convener granted, but not chaos: on this view chaos lies beyond the Weave, in the Nether, where the order runs out.</li>
<li><b>Severed lines.</b> How can ley lines run on for ten thousand years in a land torn into the elemental planes? The Convener's answer: distance in the world is not distance in the Weave. But the better answer came from across the table: when a river cuts off a bend, it leaves a pond behind. The likeness has been stolen, gratefully.</li>
<li><b>Novice and master.</b> If the distance is the same for everyone, why does the novice struggle? In the Convener's reading, the road is the same, but the novice wanders, overshoots and pays for every wrong step. Skill would then be not more power, but more exactness.</li>
<li><b>Simply arcane magic?</b> One arcanist held to the end that we were only describing arcane magic under another name. Perhaps we were. Better to leave that open than to close it badly.</li>
</ul>
<h2>IV. What follows</h2>
<ul class="points">
<li><b>Readings wanted.</b> Everyone is asked to note the ley lines they cross on their journeys, and ruins, herbs and ores that seem to follow them. How to send a reading is under <a href="../../rheography/">Rheography</a>.</li>
<li><b>The records.</b> They are to be kept in Dalaran by the Magi of Dalaran with the Covenant beside them. The colloquium will decide who may consult them before the first readings come in.</li>
<li><b>The exact readings are sealed.</b> The word that opens them was given to those at the table.</li>
<li><b>A larger cooperation.</b> The Lord-Steward hoped the evening would be one of the first steps toward a larger cooperation. So does the Convener.</li>
</ul>
<p class="voice">Thanks are owed to the Lord-Steward for his house and his patience, and to everyone at the table, for an evening that went further than anyone dared hope. The question will keep until the next table. The lines will keep longer.</p>
"""),
    dict(slug="symposion-i", title="Arcane Symposion I: Forty Voices, One Question",
         sub="An account of the first Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="27 November 2026", iso="2026-11-27", kind="Symposion I",
         place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">We brought together many perspectives and many questions, and we mean to answer them one after another. Some forty came or spoke over the evening and more than twenty stood in the circle at once, debating the arcane, exchanging arguments and thoughts.</p>
<dl class="facts"><dt>The question</dt><dd>What is arcane magic?</dd><dt>Who came</dt><dd>Magi and priests, scholars and the curious.</dd></dl>
<h2>I. What was argued</h2>
<ul class="points">
<li><b>Feeling or intellect.</b> One voice held that only the intellect can govern the art. Another answered that whoever forgets feeling forgets himself. A third wanted both, talent and understanding. This one deserves its own evening, and will have it.</li>
<li><b>Gift or cage.</b> We ended up at the Well of Eternity, as one does. If the arcane is a gift, the Highborne erred in how they received it; if a cage, in how they broke out. Perhaps both. The Highborne of old would have disagreed with all of this, at length.</li>
<li><b>Light and arcane.</b> Is a ward of the Light the same thing as a ward drawn from the ley lines? One held the Light to be a gift and the spell a work of faith. The Convener proposed that the difference lies in the source: a gift comes from another, a working from the one who works, and each rests on a different trust.</li>
<li><b>Arcane or elemental.</b> When a trogg throws fire, what exactly is he doing? Nobody wanted to call troggs magi. Nobody could quite say why not.</li>
<li><b>Cause and effect.</b> If the arcane leads from cause to effect without the steps between, does it skip them or only hide them? We did not decide.</li>
<li><b>Responsibility.</b> Fire warms or burns, and the fire does not choose. The same was said of a knife and the hand that holds it. Laws stand between the gift and its misuse, and the scholar's hunger presses against them.</li>
<li><b>Who is chosen.</b> Is the gift of magic any different from a gift for the sword, the pen, the hammer, the needle or the pail?</li>
<li><b>Found or made.</b> Is the arcane in the world before we work it, or does it arise anew each time?</li>
</ul>
<h2>II. Later in the evening: mana</h2>
<p>Once the circle had grown smaller, we turned to mana.</p>
<ul class="points">
<li><b>What mana is.</b> Nourishment, conductance, fuel or focus? Each had its defender.</li>
<li><b>Vessels.</b> Manastone and soulstone as vessels, and whether there could be such a thing as an arcane soulstone.</li>
<li><b>An experiment.</b> Conjure water at the coast and on a mountain, and compare. The results are awaited with interest, as is the name of whoever volunteers.</li>
</ul>
<h2>III. What follows</h2>
<ul class="points">
<li><b>The next question.</b> Those who attended are choosing the question and the place of the next gathering.</li>
<li><b>The next place.</b> On the place, opinion already leans heavily towards Dalaran, which has lately drawn closer to Stormwind.</li>
<li><b>One question per evening.</b> From now on, every gathering takes up one question.</li>
<li><b>Open to all.</b> Anyone is welcome, to argue or to listen.</li>
</ul>
<p class="voice">We reached no conclusion, nor did we look for one, for as a first gathering it befits that we collect as many views as we can, so that we may know better which way to navigate. If we ever agree on everything, either we have found the truth or we have stopped looking, and it is not hard to guess which is more likely.</p>
"""),
]


def _entries(accs):
    return "\n".join(
        f'<article class="entry"><div class="when"><time datetime="{a["iso"]}">{e(a["date"])}</time><small>{e(a["kind"])}</small></div>'
        f'<div><h3><a href="{a["slug"]}/">{e(a["title"])}</a></h3><p class="place">{e(a["place"])}</p><p>{e(a["sub"])}.</p></div></article>'
        for a in accs)


GROUPS = [("Symposion", "symposia", "Symposia", "The large evenings: one question, an open floor."),
          ("Colloquium", "colloquia", "Colloquia", "The smaller circle: one presenter, one piece of work.")]


def proceedings():
    secs = ""
    for prefix, sid, head, line in GROUPS:
        accs = [a for a in ACCOUNTS if a["kind"].startswith(prefix)]
        if not accs:
            continue
        secs += f"""<section class="split" id="{sid}">
<header><h2>{head}</h2><p>{line}</p></header>
<div class="ledger">{_entries(accs)}</div>
</section>
"""
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Proceedings</h1>
<p class="voice">After each gathering, one of us writes down what was argued and what was left open. Nothing here is settled, and the next table is free to take any of it up again.</p></section>
{ORN}
{secs}"""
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
<nav class="back" aria-label="Further"><a class="btn quiet" href="../">All proceedings</a> <a class="btn quiet" href="../../gatherings/">Gatherings</a></nav></div>
</article>
"""
    return page(f"proceedings/{a['slug']}/", a["title"], a["sub"], body, css="proceedings")


def files():
    out = {"proceedings/index.html": proceedings()}
    for a in ACCOUNTS:
        out[f"proceedings/{a['slug']}/index.html"] = account(a)
    return out
