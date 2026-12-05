from common import *

# Newest first. The home page takes the first entry as its teaser; entries with
# draft=True are still to be read by the author before merge.
ACCOUNTS = [
    dict(slug="colloquium-i", title="A Writing of Currents",
         sub="Being an account of the first colloquium, concerning the Leyline Rheography Project, held in Dalaran as guests of the Silver Covenant",
         date="4 December 2026", iso="2026-12-04", kind="Colloquium I",
         place="Dalaran",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">A symposion is held for disputing; a colloquium, for work. At the first colloquium there were accordingly fewer voices than at a symposion, a closer table, and a single piece of work laid in the midst of it, namely the author's own, together with one question.</p>
<dl class="facts"><dt>The question</dt><dd>Whether the ley lines may be known before they are found.</dd><dt>Those present</dt><dd>A smaller circle, by invitation, received as guests of the Silver Covenant.</dd></dl>
<p>Before all else, thanks are owed to the Silver Covenant, and to the Lord-Steward Leothen Rivel'ara in particular, who received the colloquium as guests with every privilege of the house, and was gracious enough to assure the company that it need not be overly tidy. One who arrived late inquired whether he was taking another's chair. He was, and took it nonetheless.</p>
<h2>Of the Thesis Laid Before the Table</h2>
<p>It was set forth that magic, once worked, does not vanish, but flows as water flows, along courses already worn; and that where enough of it gathers, a ley line is formed. If this be so, the lines are not scattered by chance, and may therefore be reckoned before they are found. This reckoning the author calls rheography, that is, a writing of currents. It was added that the lines themselves are certain, and only the author's knowledge of them is not.</p>
<p>A projection was then shown of how the matter is conceived. Near the Sunwell, Dalaran, Karazhan and the Maelstrom the estimate is sharp; farther from them it grows vague, and of Kalimdor scarcely anything can yet be made out. The author has taken readings in Elwynn and in Duskwood. Three fell where they were expected, one of them at the foot of the Tower of Azora. One did not, and that one is the more instructive; for where a reading and the estimate disagree, it is the estimate that must give way.</p>
<h2>Of the Matters Raised</h2>
<dl class="argued">
<dt>Of measuring and reckoning</dt><dd>It was asked why the lines should be reckoned at all, and not simply measured. The answer is that to measure them all, alone, would require a thousand years, and the times do not grant so long.</dd>
<dt>Of the spell and the slope</dt><dd>It was asked, with courtesy and with precision, whether the lines are made by spells once spent, or whether spells do no more than feed currents already present. Neither, strictly; and the author confessed to having spoken loosely. The spent spell was a figure, and not the source. The lines run where the Weave itself is folded, which is older than any caster, and what is cast follows the slope as rain finds the bed of a river.</dd>
<dt>Of other fountains of power</dt><dd>The Lord-Steward made known that the Kirin Tor keep a map of further fountains of power: one in Gilneas, in the Blackwald near the capital, another in the Hinterlands, among Highborne ruins where the great tree stands. He asked whether such places mark the rising of ley lines, and what is to be made of fountains that do not at first appear arcane. The question was put twice, and is not yet answered.</dd>
<dt>Of towers, rings and groves</dt><dd>It was proposed that the Mages' Guild might furnish the places of other towers of the art. The Tower of Ilgalar in Redridge is already marked. The Tower of Althalaxx in Darkshore, where the Dark Strand has for some time been at work, was named for a reading to come. There followed a Highborne ring in Duskwood, the Twilight Grove with its gate to the Emerald Dream, and the Grove of the Ancients. A reading near such a grove, it is to be expected, will prove strange: a pull, with no slope to account for it. To all of these one answer was given: let them be written down. If they do not fit, nothing is lost; if they do, a great deal is gained.</dd>
<dt>Of the lines and the living</dt><dd>It was asked whether the lines act upon living creatures, and whether this too should be recorded. The author holds that they do. Another held that none in his right mind could doubt it, and that the evidence reaches back to the ancients.</dd>
</dl>
<h2>Of the Weave</h2>
<p>From the groves the discourse passed to the druids, and to whether their magic be arcane at all. The greater part of the table judged that it is not, or not wholly; though it was rightly observed that separate forces may yet be intertwined. The author's own brother chose that path over the arcane, and the author cannot therefore claim to be impartial. The matter deserves an evening of its own, and shall have one.</p>
<p>It was then asked, and not for the first time, what is meant by the Weave. Let it be stated plainly. Every thing may be otherwise than it is: water may be ice or mist, a stone whole or broken. These conditions are not scattered at random, but some lie near to one another and some far. Ice lies near to water, and fire far from it. The art makes nothing; it moves a thing from one condition to another, and pays for the distance. Hence water is cheaply conjured in a storm, where it is already near in the air, and dearly in a desert. The Weave is no further thing beside the water, but only the name of that order, as a map is no further land, but the land set in order.</p>
<dl class="argued">
<dt>Of elementals</dt><dd>It was asked how such a doctrine accounts for beings composed wholly of arcane energy. The treatise does not answer this. It may be conjectured that where the Weave is drawn very taut, the tension can hold a shape of its own, as a drawn string holds a note; and that a shape held long enough begins to keep itself. A lorekeeper at the table put the matter better: that the arcane seeks to order itself, but that without guidance its order is disordered. A ley line, then, is the arcane ordering itself well, along a fold already present; an elemental is the same impulse with nothing to follow; and those who practise the art are the guidance. That is what the art is for.</dd>
<dt>Of chaos and order</dt><dd>One held the arcane to be chaos, and called the Sundering to witness. That it is volatile, none will deny. But chaos lies beyond it, in the Nether, where the order runs out. Should the order be drawn too hard, it thins, and what lies beyond leans in.</dd>
<dt>Of severed lines</dt><dd>A guest from beyond these shores asked how ley lines could persist ten thousand years in a land torn from Azeroth into the planes of the elements. Distance in the world is not distance in the Weave; fold a cloth, and its far corners touch. Yet the better answer came from across the table: when a river cuts off a bend, it leaves a pond behind. The author has since made that likeness his own, with gratitude and without apology.</dd>
<dt>Of the novice and the master</dt><dd>If the distance be the same for all, it was asked, why does the novice labour where the master does not? The road is the same; but the novice wanders, overreaches, and pays for every false step. Skill, in this light, is not greater power, but greater exactness.</dd>
<dt>Whether this be simply the arcane</dt><dd>One arcanist maintained to the last that the table had described nothing but arcane magic and its properties under another name. It may be so, and the Weave may be no more than the author's manner of drawing it. The question was left open between them rather than closed badly.</dd>
</dl>
<h2>Of What Was Asked of Those Present</h2>
<p>The mapping of the ley lines is not a labour to be undertaken alone. Those present were therefore asked to note the lines they cross upon their journeys; likewise ruins that seem promising, and herbs and ores known to grow where the current runs strong. The readings gathered thus far, and the manner of sending one, are kept under <a href="../../rheography/">Rheography</a>.</p>
<h2>Of What Follows</h2>
<p>It was proposed that what is gathered be kept in Dalaran, open to the members of the colloquium. The Lord-Steward answered that the Magi of Dalaran will keep the records, and the Covenant beside them; and it was further proposed that the colloquium decide, before the first readings come in, who may consult them. The exact readings are sealed, and the word that opens them was given to those at the table.</p>
<p>The Lord-Steward expressed the hope that the evening might prove among the first steps toward a larger cooperation. The author shares that hope, and renders thanks to him for his house and his patience, and to all who sat at the table, for an evening that went further than was hoped.</p>
<p class="voice">The question will keep until the next table. The lines will keep longer. The least that may be done is to write down where they run.</p>
"""),
    dict(slug="symposion-i", title="Forty Voices, One Question",
         sub="Being an account of the first Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="27 November 2026", iso="2026-11-27", kind="Symposion I",
         place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">Some forty came or spoke in the course of the evening, and more than twenty stood within the circle at once, which the Sanctum had not seen in some time. There was one question, and no agreement upon it; which was, perhaps, the purpose.</p>
<dl class="facts"><dt>The question</dt><dd>What is arcane magic?</dd><dt>Those present</dt><dd>Magi and priests, scholars and the merely curious, elves and those who are not.</dd></dl>
<h2>Of the Matters Disputed</h2>
<dl class="argued">
<dt>Of feeling and intellect</dt><dd>One voice held that the intellect alone can govern the art. Another answered that whoever forgets feeling forgets himself. A third would have both, talent and understanding together. The question deserves an evening of its own, and shall have one.</dd>
<dt>Of gift and cage</dt><dd>The discourse arrived, as such discourses do, at the Well of Eternity. If the arcane be a gift, the Highborne erred in the receiving of it; if a cage, in the breaking out. Perhaps both. The author's ancestors would have disagreed with all of this, and at length.</dd>
<dt>Of the Light and the arcane</dt><dd>It was asked whether a ward of the Light be the same thing as a ward drawn from the ley lines. One held the Light to be a gift, and the spell a work of faith. The author proposed three differences: who receives the gift, whence the power comes, and in what the caster places his trust.</dd>
<dt>Of the arcane and the elemental</dt><dd>When a trogg throws fire, what precisely is he doing? None would call troggs magi. None could quite say why not.</dd>
<dt>Of cause and effect</dt><dd>If the arcane leads from cause to effect without the steps between, does it pass over them, or only conceal them? This was not decided.</dd>
<dt>Of responsibility</dt><dd>Fire warms or burns, and the fire does not choose. The same was said of a knife and of the hand that holds it. Laws stand between the gift and its misuse, and the hunger of the scholar presses against them.</dd>
<dt>Of who is chosen</dt><dd>Is the gift of magic any different from a gift for the sword, the pen, the hammer, the needle or the pail?</dd>
<dt>Of the found and the made</dt><dd>Is the arcane in the world before it is worked, or does it arise anew with every working?</dd>
</dl>
<h2>Of Mana</h2>
<p>When the circle had grown smaller, the discourse turned to mana: whether it be nourishment, conduction, fuel or focus. Each had its defender. Manastone and soulstone were considered as vessels, and whether there might be such a thing as an arcane soulstone. An experiment was proposed: that water be conjured at the coast and again upon a mountain, and the two compared. The results are awaited with interest, as is the name of whoever volunteers.</p>
<h2>Of What Followed</h2>
<p>It was resolved that those who attend shall choose the question and the place of each gathering to come, and that every gathering shall take up a single question. As to the place, the company favoured Dalaran by a wide margin, and Dalaran had its turn a week later, at the smaller table of the <a href="../colloquium-i/">first colloquium</a>; the second symposion was held once more in the Wizard's Sanctum. All are welcome, whether to dispute or to listen.</p>
<p class="voice">No conclusion was reached, nor was one sought. Should the Symposion ever agree upon everything, either the truth has been found or the search abandoned, and it is not difficult to say which is the likelier.</p>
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
