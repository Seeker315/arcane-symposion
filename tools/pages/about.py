from common import *

RULES = [
    ("Be courteous.", "Treat everyone here with civility. Harassment, slurs, and discrimination of any kind are not tolerated. One may dispute a theory as fiercely as one likes; one may not dispute the worth of the person who holds it."),
    ("Keep the two worlds apart.", "In-character channels are for roleplay, out-of-character channels for everything else. Quarrels between characters remain between characters, and are not carried to the table."),
    ("Keep it fit for a library.", "No NSFW, graphic, or otherwise unsuitable content, in any channel."),
    ("Write only your own character.", "No one else's character is yours to move, wound, or decide for. Ask before your story touches someone else's."),
    ("No advertising without leave.", "Guild recruitment, other servers, and promotions require permission first. Event invitations from friends of the Symposion are generally welcome, provided one asks."),
    ("Discord's own laws apply.", "The Discord Community Guidelines and Terms of Service hold here as everywhere. The Symposion has no authority to suspend them, and no wish to."),
    ("On disputes.", "Concerns go to the Convener in private, not into public channels. The Convener's decision is final, and is reached, as far as possible, with fairness and without haste."),
]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


CHANNELS = [
    ("announcements", "Dates, places, and the vote on the next question."),
    ("character-profiles", "Introduce your character, before the first evening or after it."),
    ("interview-with-the-symposion", "One question, many answers, all in character."),
    ("lorediscussion", "Debates on lore, for whatever the evenings leave unsettled."),
    ("lf-rp", "Find a partner for a smaller scene. Pick up the Open for RP role to be pinged."),
    ("letter-correspondence", "Letters between characters."),
    ("hearsay", "What is whispered in Dalaran. True or otherwise."),
    ("publications", "Treatises and essays, written in character."),
    ("proceedings", "The account of each gathering, with room underneath to disagree with it."),
]


def about():
    def rule_text(i, x):
        x = e(x)
        if i == 6:
            x = x.replace("the Convener", '<a href="#contact">the Convener</a>', 1)
        return x
    rules = "".join(f'<li><span class="n">{ROMAN[i]}</span><div><h3>{e(t)}</h3><p>{rule_text(i, x)}</p></div></li>'
                    for i, (t, x) in enumerate(RULES))
    chan = "".join(f'<li><span class="ch">#{e(c)}</span><span class="what">{e(t)}</span></li>' for c, t in CHANNELS)
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>About</h1>
<p class="voice">You do not need to be an expert. You need a question.</p></section>
{ORN}
<section class="split">
<header><h2>What the Symposion is</h2></header>
<div class="measure"><p>The Arcane Symposion is a roleplay circle on WoW Forever EU, on the Alliance side, for anyone who cares about how magic works: mages, priests, druids, warlocks, scholars, and people who simply like a good argument.</p>
<p>We meet on two kinds of evening, the large symposion and the smaller colloquium. <a href="../gatherings/">Gatherings</a> describes both and says when and where the next one is held.</p>
<p>Between the evenings the argument goes on in letters, rumours and essays.</p></div>
</section>
{pano("symposion-i-hall", "The long hall of the Wizard's Sanctum with tall windows and candles, guests in robes scattered across the floor, the green portal glowing at the far end.", "The Wizard's Sanctum, Stormwind, on the evening of the first symposion.", up="../", pos="62% 50%")}
<section class="split" id="first-evening">
<header><h2>Your first evening</h2><p>Less is required of you than you fear.</p></header>
<div class="measure first">
<p>Bring a character who can reach the Mage Quarter. <span class="ooc">(( WoW Forever EU, Alliance. Neutral characters are welcome. The Horde cannot reach Stormwind or Dalaran, so we cannot host it. Everything is in English. ))</span></p>
<p>The place of each evening is given with it on <a href="../gatherings/">Gatherings</a>.</p>
<p>To speak, step forward into the circle. Listening is just as welcome, and most of us began that way. <span class="ooc">(( Out-of-character remarks go in double brackets, like these. ))</span></p>
<p>Nobody will test what you know, and coming once commits you to nothing.</p>
<p>When a symposion ends, the next question is put to a vote. <span class="ooc">(( The vote runs on Discord. ))</span></p>
</div>
</section>
<section class="split">
<header><h2>Between the evenings</h2><p class="ooc">(( Channels on the Symposion's Discord. ))</p></header>
<div><ul class="channels">{chan}</ul>
<p class="join"><a class="btn" href="{e(DISCORD)}" rel="noopener">Join us on Discord</a></p></div>
</section>
{pano("symposion-i-portal", "Guests in robes and armour stand in loose groups beside the violet-ringed portal of the Wizard's Sanctum, one with a staff raised.", "Arcane Symposion I, 27 November 2026.", up="../", pos="30% 50%")}
<section class="split" id="rules">
<header><h2>Rules of the Symposion</h2><p>The Symposion asks very little of its guests. What it does ask, it asks in earnest.</p></header>
<div><ol class="rules">{rules}</ol>
<p class="closing voice">A place at the Symposion confers no rank, title, or obligation whatsoever, which several guests have found to be its chief attraction.</p></div>
</section>
<section class="split" id="contact">
<header><h2>Reaching the Convener</h2></header>
<div class="measure">
<p>The Convener is Magister Ael'tharyn Leywielder, who keeps the Symposion's calendar, its rules and, when required, its peace.</p>
<p>Write to the Magister with questions; with an evening you would like to hold with us, or to invite us to (rule V); with a work of your own you wish to place before the Symposion; and with any dispute (rule VII).</p>
<p class="ooc">(( Whisper Aeltharyn Leywielder in game, without the apostrophe, or join our Discord and ask there. There is no e-mail address and no form. ))</p>
<p class="join"><a class="btn" href="{e(DISCORD)}" rel="noopener">Join us on Discord</a></p>
<p>The Magister answers every letter but does not go looking for them. Those who wait to be addressed first have so far waited in vain.</p>
</div>
</section>
<section class="split">
<header><h2>A note on the Golem</h2></header>
<div class="measure"><p>The Arcane Golem posts questions, reminders and announcements. It cannot read messages, see the member list or store anything. Replies are for each other, not for it. Questions about the server go to <a href="#contact">the Convener</a>.</p></div>
</section>
<section class="split privacy" id="privacy">
<header><h2>Privacy</h2></header>
<div class="measure"><p class="ooc">(( This site sets no cookies, runs no trackers and loads nothing from other servers. It is hosted on GitHub Pages, which keeps the usual server logs. Links to Discord and Google Drive follow those services' own rules. ))</p></div>
</section>
"""
    return page("about/", "About",
                "The Arcane Symposion, a magic-minded roleplay circle on WoW Forever EU (Alliance): your first evening, our Discord, the rules, and how to reach the Convener.",
                body, css="about")



def files():
    return {"about/index.html": about()}
