from common import *

# Newest first. The home page takes the first entry as its teaser; entries with
# draft=True are still to be read by the author before merge.
ACCOUNTS = [
    dict(slug="symposion-ii", title="Arcane Symposion II: Fifty Voices, Three Powers",
         og_q="The Light, the fel and the arcane. One power, or three?",
         sub="An account of the second Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="5 December 2026", iso="2026-12-05", kind="Symposion II",
         image=dict(name="symposion-ii-circle", size=(1910, 949), pos="50% 70%", og_pos="50% 60%",
                    alt="Guests in robes and armour stand in a wide circle on the stone floor of the Wizard's Sanctum, before the great green portal in its violet-runed ring."),
         place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">Some fifty came or spoke over the evening, ten more than at the first Symposion, and about twenty-five stepped into the circle to argue. The circle did not always keep its shape, though most of the arguments held up well enough.</p>
<dl class="facts"><dt>The question</dt><dd>The Light, the fel, and the arcane. One power seen from three sides, or three powers that only seem to touch?</dd><dt>Who came</dt><dd>Priests, paladins, magi and arcanists, a warlock, a few soldiers and scholars, and some who were simply curious.</dd></dl>
<h2>I. Is the Light good?</h2>
<ul class="points">
<li><b>Opposites.</b> The first voice held the Light and the fel to be exact opposites, since the Light was born to protect and the fel to corrupt. The reply came quickly. If they were opposites, they would lie on one scale, and so in a sense be the same.</li>
<li><b>Good in itself.</b> A paladin argued that the Light is not good on its own. It answers those who believe their cause is righteous, which is a different matter.</li>
<li><b>The uncomfortable question.</b> A priest asked what it says about the Light that a man consumed by hatred can still wield it. And which is more dangerous: a warlock who knows the evil he is capable of, or a priest utterly convinced he can do no wrong? The Scarlet Crusade came up. The Lord-Steward of the Silver Covenant reminded us that there is no single Crusade, only chapters under one banner, and that some of the Forsaken wield the Light as well.</li>
<li><b>What it feels like.</b> The same priest feels the Light pass through him rather than come from him, yet it asks faith, concentration and a sincere wish to ease suffering. A gnome who studied the arcane sciences in Gnomeregan before turning to the Light called the arcane a rush: lightning one cannot stop, only give a circuit to run through. A priestess asked why her mouth goes dry after a night of healing, just as a mage's does. So prayer, it seems, needs some technique too. Here a scribe in the circle asked for a pause to write it all down. It was granted, and we mean to allow such pauses in future.</li>
<li><b>The wrong question.</b> A young apprentice held that it does not much matter whether they are one or three, and that the better question is why we think of them differently. An archmage was not ready to set the question of their nature aside. If two spells leave the same mark, he still wants to know what each drew upon and what it cost.</li>
</ul>
<h2>II. The fel</h2>
<ul class="points">
<li><b>Temptation or nature.</b> The priest drew a line between them. In his view the arcane corrupts by temptation, while the fel corrupts by its very nature. An arcanist of our own kin held that the fel withers life around it whatever the skill or the intention of its wielder, and that to equate it with the arcane is an insult to our art.</li>
<li><b>A warlock speaks.</b> A warlock among us asked to be heard. The fel, she said, is a tool that wants more care, and its students would handle it better in halls like this one, with proper books and teachers, than in cellars. Some laughed. Others asked that she be allowed to finish, and she did. The priest answered with two questions. Can its wielder always refuse the price? If not, who is wielding whom? And can schooling remove the price, or only teach us to pay it more neatly? And who pays?</li>
<li><b>What it leaves behind.</b> A soldier among us has fought it. A man slain in the snow leaves a trail of blood and a family to grieve. A scrap of fel-touched cloth left on the grass leaves death itself. He has friends who went to Hyjal and came back alive, but changed. Asked whether the fel costs more than its wielder, he said: "It costs the whole world." The hall was quiet for a while afterwards.</li>
<li><b>Fire and the blade.</b> Others held that the arcane has done worse, with the Sundering as the obvious example, and that a fire can scorch a valley too. The talk kept returning to the wielder's morals, and one of our own pointed this out.</li>
<li><b>Balance.</b> If the elements check one another, might the Light, the fel and the arcane be parts of one balance? The priest: evil creates nothing, it only corrupts what already exists. The priestess: then shadow belongs on that list. Nobody took it up, so shadow will need an evening of its own.</li>
</ul>
<h2>III. The arcane, at last</h2>
<ul class="points">
<li><b>Silence.</b> Asked about our own art, the magi among us had the least to say of anyone.</li>
<li><b>Addiction.</b> The old laws were recited: the arcane is powerful, corrupting, addictive, and draws the notice of the Twisting Nether to its wielder. The archmage: some come to crave the sensation, others grow so used to solving everything with a spell that they forget they have a choice. A gnome held that humans and gnomes are not addicted at all. Elves, in her view, are simply made differently, and gnomes have had the same trouble with technology. A young arcanist asked whether we might be taking the lack of symptoms as proof that nothing is wrong.</li>
<li><b>And the Light?</b> Ael'tharyn asked, unkindly, a priest who loses faith loses the power. Is that not a dependency too? The arcanist: is a craftsman who loses an arm addicted to his work? Someone answered that the craftsman mourns his work but does not lie awake craving the hammer. One of our kin said that you do not miss a hammer the way you miss the air in your lungs. The young arcanist raised the matter of time. A people shaped by magic over millennia cannot simply be set beside peoples who came to it much later.</li>
<li><b>Crossing over.</b> Could a priest wield the fel, or a warlock the Light? Nobody in the circle had tried. The priest thought a warlock might, given sincere faith. An old wizard knew of no warlock who ever returned to a former discipline.</li>
</ul>
<h2>IV. A thesis, and an objection</h2>
<ul class="points">
<li><b>The thesis, as proposed by Magister Ael'tharyn Leywielder.</b> The arcane travels. It carries a thing from where it is to where it should be, and the caster pays for every step. The Light does not travel. It makes a thing what it was meant to be, all at once, and so asks faith rather than training. The fel goes across where there is no road, and leaves a scar where the arcane leaves a path. Three powers, then, working on one world, which is why they meet and why the meeting so often hurts.</li>
<li><b>Nothing to calculate?</b> The priestess stepped in at once. The priest followed: it took him years to learn to tend a simple wound. Of two priests of equal faith, a novice and a veteran, who would hand a wounded child to either without a second thought? "Faith allows us to call upon the Light. Knowledge teaches us how to serve others through it. And wisdom, I hope, teaches us when to exercise restraint."</li>
<li><b>Left open.</b> The objection came late, and the hour ran out before it could be argued through. Whether training is the heart of the Light or only its craft, and whether there are things that weigh more than either, remains to be settled. The thesis is contested and will be taken up again.</li>
<li><b>To take home.</b> If faith and training both open the door, does the power choose the wielder, or is it the other way round?</li>
</ul>
<h2>V. What follows</h2>
<ul class="points">
<li><b>The next gathering.</b> Its date and its form are put to a vote on our <a href="https://discord.gg/AWpTPvu4r5" rel="noopener">Discord</a>.</li>
<li><b>Owed.</b> An evening on shadow.</li>
<li><b>For the record.</b> Notes were taken on behalf of an absent gnome mage, with a pen he had over-engineered. We hope they reach him.</li>
</ul>
<p class="voice">We came with three powers and a neat answer, and went home with the powers, the answer and a good objection to it. If the circle ever agrees too quickly again, someone in it will say so, and we shall be glad of them.</p>
"""),
    dict(slug="colloquium-i", title="Colloquium I: A Writing of Currents",
         og_q="May the ley lines be known before they are found?",
         sub="An account of the first colloquium, on the Leyline Rheography Project, held in Dalaran as guests of the Silver Covenant",
         date="4 December 2026", iso="2026-12-04", kind="Colloquium I",
         image=dict(name="colloquium-i-cafe", size=(1640, 1010), pos="50% 50%",
                    alt="Seen from above the stairs, guests sit at small tables around green carpets in a candlelit hall in Dalaran, while one speaker stands at the centre."),
         place="Dalaran",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">A symposion is for arguing; a colloquium is for work. Fewer voices, a closer table, and one piece of work laid out in the middle of it. This time it was the Leyline Rheography Project, brought to the table by Magister Ael'tharyn Leywielder with one question.</p>
<dl class="facts"><dt>The question</dt><dd>May the ley lines be known before they are found?</dd><dt>Who came</dt><dd>A smaller circle by invitation, magi and scholars, as guests of the Silver Covenant.</dd></dl>
<p>Our thanks go first to the Silver Covenant and to Lord-Steward Leothen Rivel'ara, who received us as guests with every privilege of the house and assured us there was no need to be extra tidy. One latecomer asked whether he was taking someone's chair. He was, and took it anyway.</p>
<h2>I. What was laid on the table</h2>
<ul class="points">
<li><b>The thesis, as proposed by Magister Ael'tharyn Leywielder.</b> Magic that has been worked does not vanish. It flows like water along paths already worn, and where enough of it gathers, a ley line forms. If that holds, the lines are not scattered at random and can be worked out. Hence the name rheography: a writing of currents. The lines, the thesis holds, are certain; the knowledge of them is not.</li>
<li><b>The projection.</b> Near the Sunwell, Dalaran, Karazhan and the Maelstrom the estimate is sharp; further away it grows vague, and Kalimdor can barely be made out at all.</li>
<li><b>The first readings.</b> Elwynn and Duskwood were walked in person. Three readings fell where they were expected, one at the foot of the Tower of Azora. One did not, and that one is the more interesting: where a reading and the estimate disagree, the estimate gives way.</li>
</ul>
<h2>II. What was asked</h2>
<ul class="points">
<li><b>Measure or estimate.</b> Why not simply measure the lines? Because measuring them all alone would take a thousand years, and the times do not grant so long.</li>
<li><b>Spell or slope.</b> Are the lines made by spent spells, or do spells only feed currents already there? Neither quite, it turned out, and the thesis had been put too loosely. On the proposed account, the lines run where the Weave itself is folded, which is older than any caster, and what is cast follows the slope, as rain finds the riverbed.</li>
<li><b>Other fountains of power.</b> The Lord-Steward told us the Kirin Tor keep a map of further fountains: one in the Blackwald of Gilneas, another among Highborne ruins in the Hinterlands. Do they mark where ley lines surface, and what of fountains that do not seem arcane at first? He asked twice. The question still stands.</li>
<li><b>Towers, rings and groves.</b> The Tower of Ilgalar in Redridge is already marked. The Tower of Althalaxx in Darkshore was named for a reading to come, as were a Highborne ring in Duskwood, the Twilight Grove and the Grove of the Ancients. Near a grove a strange reading is expected: a pull with no slope to show for it. The answer to all of them: write them down. If they do not fit, we have lost nothing. If they do, we have gained a great deal.</li>
<li><b>Lines and the living.</b> Do the lines act on living creatures? The thesis says they do. Another held that no one in their right mind could doubt it.</li>
</ul>
<h2>III. Later in the evening: the Weave</h2>
<p>From the groves we came to the druids, and from there to the Weave as Ael'tharyn means it.</p>
<ul class="points">
<li><b>Druids.</b> Is their magic arcane at all? Most of the table thought not, or not wholly, though separate forces can still intertwine. Ael'tharyn's own brother chose that path over the arcane, so neutrality was not on offer. This one deserves its own evening.</li>
<li><b>The Weave, as proposed by Magister Ael'tharyn Leywielder.</b> The proposal runs thus: everything can be otherwise than it is, and the conditions it might be in lie near or far from each other, ice near water, fire far from it. The art makes nothing; it moves a thing from one condition to another and pays for the distance. If so, that would be why water is cheap to conjure in a storm and dear in a desert.</li>
<li><b>Elementals.</b> How would this account for beings made wholly of arcane? The guess offered: where the Weave is drawn very taut, the tension can hold a shape, as a pulled string holds a note. A lorekeeper at the table said it better: the arcane seeks to order itself, but without guidance its order is messy. A ley line is the arcane ordering itself well; an elemental is the same urge with nothing to follow; and we are the guidance.</li>
<li><b>Chaos or order.</b> One called the arcane chaos and pointed to the Sundering. Volatile, yes, came the answer, but not chaos: on this view chaos lies beyond the Weave, in the Nether, where the order runs out.</li>
<li><b>Severed lines.</b> How can ley lines run on for ten thousand years in a land torn into the elemental planes? One answer: distance in the world is not distance in the Weave. The better one came from across the table: when a river cuts off a bend, it leaves a pond behind. The likeness has been stolen, gratefully.</li>
<li><b>Novice and master.</b> If the distance is the same for everyone, why does the novice struggle? On the proposed reading, the road is the same, but the novice wanders, overshoots and pays for every wrong step. Skill would then be not more power, but more exactness.</li>
<li><b>Simply arcane magic?</b> One arcanist held to the end that we were only describing arcane magic under another name. Perhaps we were. Better to leave that open than to close it badly.</li>
</ul>
<h2>IV. What follows</h2>
<ul class="points">
<li><b>Readings wanted.</b> Everyone is asked to note the ley lines they cross on their journeys, and ruins, herbs and ores that seem to follow them. How to send a reading is under <a href="../../rheography/">Rheography</a>.</li>
<li><b>The records.</b> They are to be kept in Dalaran by the Magi of Dalaran with the Covenant beside them. The colloquium will decide who may consult them before the first readings come in.</li>
<li><b>The exact readings are sealed.</b> The word that opens them was given to those at the table.</li>
<li><b>A larger cooperation.</b> The Lord-Steward hoped the evening would be one of the first steps toward a larger cooperation. So do we.</li>
</ul>
<p class="voice">Thanks are owed to the Lord-Steward for his house and his patience, and to everyone at the table, for an evening that went further than anyone dared hope. The question will keep until the next table. The lines will keep longer.</p>
"""),
    dict(slug="symposion-i", title="Arcane Symposion I: Forty Voices, One Question",
         og_q="What is arcane magic?",
         sub="An account of the first Arcane Symposion, held in the Wizard's Sanctum of Stormwind",
         date="27 November 2026", iso="2026-11-27", kind="Symposion I",
         image=dict(name="symposion-i-circle", size=(5120, 1440), pos="40% 50%", og_pos="45% 50%",
                    alt="Some twenty figures in robes stand in a wide circle on the stone floor of the Wizard's Sanctum, before a swirling green portal, while one speaker stands in the light at its centre."),
         place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         author="Magister Ael'tharyn Leywielder",
         credit="Account by Ael'tharyn Leywielder, drawn from the evening itself",
         body="""
<p class="voice">We brought together many perspectives and many questions, and we mean to answer them one after another. Some forty came or spoke over the evening and more than twenty stood in the circle at once, debating the arcane, exchanging arguments and thoughts.</p>
<dl class="facts"><dt>The question</dt><dd>What is arcane magic?</dd><dt>Who came</dt><dd>Magi and priests, scholars and the curious.</dd></dl>
<h2>I. What was argued</h2>
<ul class="points">
<li><b>Feeling or intellect.</b> One voice held that only the intellect can govern the art. Another answered that whoever forgets feeling forgets himself. A third wanted both, talent and understanding. This one deserves its own evening, and will have it.</li>
<li><b>Gift or cage.</b> We ended up at the Well of Eternity, as one does. If the arcane is a gift, the Highborne erred in how they received it; if a cage, in how they broke out. Perhaps both. Our ancestors would have disagreed with all of this, at length.</li>
<li><b>Light and arcane.</b> Is a ward of the Light the same thing as a ward drawn from the ley lines? One held the Light to be a gift and the spell a work of faith. As the difference, Ael'tharyn proposed the gift of the one who works, the source, and the trust placed in the working.</li>
<li><b>Arcane or elemental.</b> When a trogg throws fire, what exactly is he doing? Nobody wanted to call troggs magi. Nobody could quite say why not.</li>
<li><b>Cause and effect.</b> If the arcane leads from cause to effect without the steps between, does it skip them or only hide them? We did not decide.</li>
<li><b>Responsibility.</b> Fire warms or burns, and the fire does not choose. The same was said of a knife and the hand that holds it. Laws stand between the gift and its misuse, and the scholar's hunger presses against them.</li>
<li><b>Who is chosen.</b> Is the gift of magic any different from a gift for the sword, the pen, the hammer, the needle or the pail?</li>
<li><b>Found or made.</b> Is the arcane in the world before we work it, or does it arise anew each time?</li>
</ul>
<h2>II. Later in the evening: mana</h2>
<p>Once the circle had grown smaller, we turned to mana.</p>
<ul class="points">
<li><b>What mana is.</b> Is it nourishment, conductance, fuel or focus? Each had its defender.</li>
<li><b>Vessels.</b> Manastone and soulstone as vessels, and whether there could be such a thing as an arcane soulstone.</li>
<li><b>An experiment.</b> Conjure water at the coast and on a mountain, and compare. We look forward to the results, and to learning who volunteers.</li>
</ul>
<h2>III. What follows</h2>
<ul class="points">
<li><b>The next question.</b> Those who attended are choosing the question and the place of the next gathering.</li>
<li><b>The next place.</b> On the place, they are already overwhelmingly in favour of Dalaran, which recently turned towards Stormwind.</li>
<li><b>One question per evening.</b> From now on, every gathering takes up one question.</li>
<li><b>Open to all.</b> Anyone is welcome, to argue or to listen.</li>
</ul>
<p class="voice">We reached no conclusion, nor did we look for one, for as a first gathering it befits that we collect as many views as we can, so that we may know better which way to navigate. If we ever agree on everything, either we have found the truth or we have stopped looking, and we know which is more likely.</p>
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
    im = a.get("image")
    fig = pano(im["name"], im["alt"], up="../../", pos=im["pos"], size=im["size"], eager=True, cls="account-pano") if im else ""
    body = f"""{draft}
<article class="account">
{fig}
<header class="hero" style="padding-bottom:0"><h1>{e(a["title"])}</h1>
<p class="voice">{e(a["sub"])}</p>
<p class="meta"><time datetime="{a["iso"]}">{e(a["date"])}</time> · {e(a["place"])}</p></header>
{ORN}
<div class="measure prose">{a["body"]}
<p class="sign">{e(a["author"])}</p>
<nav class="back" aria-label="Further"><a class="btn quiet" href="../">All proceedings</a> <a class="btn quiet" href="../../gatherings/">Gatherings</a></nav></div>
</article>
"""
    og = None
    if a.get("og_q"):
        og = dict(image=f"assets/og/{a['slug']}.jpg", alt=a["image"]["alt"] if a.get("image") else a["title"],
                  desc=f'{a["sub"]}. The question: {a["og_q"]}')
    return page(f"proceedings/{a['slug']}/", a["title"], a["sub"], body, css="proceedings", og=og)


def files():
    out = {"proceedings/index.html": proceedings()}
    for a in ACCOUNTS:
        out[f"proceedings/{a['slug']}/index.html"] = account(a)
    return out
