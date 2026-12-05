from common import *

RULES = [
    ("Be courteous.", "Treat everyone here with civility. Harassment, slurs, and discrimination of any kind are not tolerated. One may dispute a theory as fiercely as one likes; one may not dispute the worth of the person who holds it."),
    ("Keep the two worlds apart.", "In-character channels are for roleplay, out-of-character channels for everything else. Quarrels between characters remain between characters, and are not carried to the table."),
    ("Keep it fit for a library.", "No NSFW, graphic, or otherwise unsuitable content, in any channel."),
    ("Write only your own character.", "No one else's character is yours to move, wound, or decide for. Ask before your story touches someone else's."),
    ("No advertising without leave.", "Guild recruitment, other servers, and promotions require permission first. Event invitations from friends of the Symposion are generally welcome, provided one asks."),
    ("Discord's own laws apply.", "The Discord Community Guidelines and Terms of Service hold here as everywhere. The Symposion has no authority to suspend them, and no wish to."),
    ("On disputes.", "Concerns go to the Convener by direct message, not into public channels. The Convener's decision is final, and is reached, as far as possible, with fairness and without haste."),
]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def about():
    rules = "".join(f'<li><span class="n">{ROMAN[i]}</span><div><h3>{e(t)}</h3><p>{e(x)}</p></div></li>'
                    for i, (t, x) in enumerate(RULES))
    chans = [("interview-with-the-symposion", "One question, many answers, all in character."),
             ("letter-correspondence", "Letters between characters."),
             ("hearsay", "What is whispered in Dalaran. True or otherwise."),
             ("lf-rp", "Find a partner for a smaller scene. Pick up the Open for RP role to be pinged."),
             ("publications", "Treatises and essays, written in character.")]
    chan = "".join(f'<div class="inst" style="cursor:default"><div><h3>#{c}</h3><p>{e(t)}</p></div></div>' for c, t in chans)
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>About</h1>
<p class="voice">You do not need to be an expert. You need a question.</p></section>
{ORN}
<section class="split">
<header><h2>What the Symposion is</h2></header>
<div class="measure"><p>We are a roleplay circle on WoW Forever (EU, Alliance) for anyone who cares about how magic works: mages, priests, druids, warlocks, scholars, and people who simply like a good argument.</p>
<p>The Symposion meets in two ways. The symposion proper is the large evening, an open debate on a topic chosen by vote. The colloquium is a smaller circle around one presenter. Between the evenings the conversation goes on in letters, rumours and essays.</p></div>
</section>
<section class="split">
<header><h2>Between the evenings</h2><p>Channels on the Symposion's Discord.</p></header>
<div class="instruments">{chan}</div>
</section>
<section class="split" id="rules">
<header><h2>Rules of the Symposion</h2><p>The Symposion asks very little of its guests. What it does ask, it asks in earnest.</p></header>
<div><ol class="rules">{rules}</ol>
<p class="closing voice">A place at the Symposion confers no rank, title, or obligation whatsoever, which several guests have found to be its chief attraction.</p></div>
</section>
<section class="split">
<header><h2>A note on the Golem</h2></header>
<div class="measure"><p>The Arcane Golem posts questions, reminders and announcements. It cannot read messages, see the member list or store anything. Replies are for each other, not for it. Questions about the server go to a Convener.</p></div>
</section>
"""
    return page("about/", "About", "What the Arcane Symposion is, how it gathers, and its rules.", body)



def files():
    return {"about/index.html": about()}
