#!/usr/bin/env python3
"""Baut die Seiten des Arcane Symposion aus einer Vorlage.
Aufruf: python3 tools/build.py  (schreibt index.html, works/, gatherings/, proceedings/, about/)
Inhalte stehen unten in diesem Skript; Zusammenkünfte in GATHERINGS."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Discord-Einladung: leer lassen, solange nicht freigegeben
DISCORD = ""

AELT = "https://seeker315.github.io/aeltharyn"
DRIVE_GT = "https://drive.google.com/file/d/1OaZ_FRNrJwYB1bRKFwbzDlx5xZFZvl07/view"
DRIVE_SS = "https://drive.google.com/file/d/1B_tLDK62ZnaPobY9Mwptr5u-EirUbgNt/view"

# Zeiten in Serverzeit (Europe/Berlin). Vergangene rutschen per Skript nach unten.
GATHERINGS = [
    dict(kind="Symposion", title="Symposion I: What Is Arcane Magic?",
         start="2026-11-27T20:00:00+01:00", place="The Wizard's Sanctum, Stormwind",
         text="The first evening. Some forty came or spoke, and more than twenty stood in the circle at once.",
         account="proceedings/symposion-i/"),
    dict(kind="Colloquium", title="Colloquium I: The Leyline Rheography Project",
         start="2026-12-04T20:00:00+01:00", place="The Silver Enclave, Dalaran",
         text="Whether the ley lines may be known before they are found. Presented by Magister Ael'tharyn Leywielder, under the hosting of the Silver Covenant."),
    dict(kind="Symposion", title="Symposion II: The Light, the Fel, and the Arcane",
         start="2026-12-05T20:00:00+01:00", place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         text="One power, or three? An open debate for mages, priests, warlocks and every curious mind. Students of the fel are welcome as lawful guests of the city. Discuss the art, do not demonstrate it."),
]

NAV = [("", "The Symposion"), ("works/", "Works"), ("gatherings/", "Gatherings"),
       ("proceedings/", "Proceedings"), ("about/", "About")]

SEAL = '<svg aria-hidden="true" viewBox="0 0 100 100"><defs><mask id="m"><rect width="100" height="100" fill="#fff"/><circle cx="50" cy="16.5" r="10.2" fill="#000"/></mask></defs><g fill="#ffe096"><circle cx="50" cy="22" r="12" mask="url(#m)"/><path d="M21,47.5 H79 C77.5,59 65.5,67 50,67 C34.5,67 22.5,59 21,47.5 Z"/><path d="M46.6,66 H53.4 L52.4,77 H47.6 Z"/><path d="M36,84 C38,78.5 44,76.5 50,76.5 C56,76.5 62,78.5 64,84 Z"/></g><g fill="none" stroke="#ffe096" stroke-width="2.8" stroke-linecap="round"><path d="M24.5,53 C15,55.5 9,51 10.5,45.5 C11.8,41 17.5,41 18.2,45.2"/><path d="M75.5,53 C85,55.5 91,51 89.5,45.5 C88.2,41 82.5,41 81.8,45.2"/></g></svg>'

ORN = '<div class="orn" aria-hidden="true"><i></i></div>'
e = html.escape


def page(slug, title, desc, body, script=""):
    depth = slug.count("/")
    up = "../" * depth
    nav = "".join(
        f'<li><a href="{up}{href}"{" aria-current=page" if href == slug else ""}>{label}</a></li>'
        for href, label in NAV)
    full = "The Arcane Symposion" if not slug else f"{title} · The Arcane Symposion"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta name="theme-color" content="#030307">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/fonts/Cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header class="top">
<a class="mark" href="{up}">{SEAL}The Arcane Symposion</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</header>
<main>
{body}
</main>
<footer>
<div class="line">The Arcane Symposion · WoW Forever EU · Alliance</div>
<div><i>A fan work, not affiliated with Blizzard Entertainment.</i></div>
</footer>
{script}
</body>
</html>
"""


def gathering_entries(up=""):
    out = []
    for g in GATHERINGS:
        acc = (f' <a href="{up}{g["account"]}">Read the account</a>' if g.get("account") else "")
        out.append(
            f'<article class="entry" data-start="{g["start"]}">'
            f'<div class="when"><time datetime="{g["start"]}">{g["kind"]}</time><small></small></div>'
            f'<div><h3>{e(g["title"])}</h3><p class="place">{e(g["place"])}</p><p>{e(g["text"])}{acc}</p></div></article>')
    return "\n".join(out)


# Datum lesbar machen, Vergangenes absetzen, "tonight" / "tomorrow" erkennen
WHEN_JS = """<script>
(()=>{const now=new Date(),day=d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()).getTime();
const fmt=new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long'});
const tm=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Berlin'});
document.querySelectorAll('.entry[data-start]').forEach(el=>{const d=new Date(el.dataset.start),diff=(day(d)-day(now))/864e5;
 const t=el.querySelector('time'),s=el.querySelector('small');
 if(d.getTime()+3*36e5<now.getTime()){el.classList.add('past');t.textContent='Held';s.textContent=fmt.format(d);el.parentNode.appendChild(el);return}
 t.textContent=diff===0?'Tonight':diff===1?'Tomorrow':fmt.format(d);
 s.textContent=(diff<=1?'':'')+tm.format(d)+' server time';});
document.querySelectorAll('[data-hide-past] .entry.past').forEach(el=>el.remove());
const L=document.querySelector('[data-upcoming]');if(L&&!L.querySelector('.entry:not(.past)')){const p=document.createElement('p');p.className='empty';p.textContent='No gathering is announced yet. Dates appear here and in the announcements as soon as they are set.';L.prepend(p)}
})();
</script>"""


def home():
    invite = (f'<a class="btn" href="{e(DISCORD)}" rel="noopener">Join the Symposion on Discord</a>'
              if DISCORD else
              '<p class="soft small">Invitations are given in Dalaran. Ask any member for a seat.</p>')
    body = f"""
<section class="hero">
<img class="sigil" src="assets/medallion.webp" width="240" height="240" alt="The seal of the Symposion: a kylix beneath a crescent moon, ringed with glyphs">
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
<header><h2>Works</h2><p>Some members' research has grown beyond the table.</p><a class="btn quiet" href="works/">The library</a></header>
<div class="instruments">
<a class="inst" href="works/#treatises"><div><h3>A General Theory of the Arcane</h3><p>Concerning the Weave of Possible Forms. A treatise of the High Order.</p></div><span class="go">Read</span></a>
<a class="inst" href="works/#treatises"><div><h3>On Sound and Silence</h3><p>The nature of sound and the arcane means of its governance.</p></div><span class="go">Read</span></a>
<a class="inst" href="{AELT}/weave/projection/"><div><h3>The Projection</h3><p>How the Weave unfolds, shown as it was shown at the table.</p></div><span class="go">Open</span></a>
<a class="inst" href="{AELT}/rheography/"><div><h3>The Leyline Rheography Project</h3><p>Where the ley lines run, estimated, read in the field and corrected.</p></div><span class="go">Open</span></a>
</div>
</section>
<section class="split">
<header><h2>Proceedings</h2><p>What was said, argued and left unresolved.</p></header>
<div><p class="measure">After each gathering an account is written down. The accounts are collected here, so that an argument begun at one table can be taken up at the next.</p><a class="btn quiet" href="proceedings/">Read the proceedings</a></div>
</section>
"""
    return page("", "The Arcane Symposion",
                "A World of Warcraft roleplay society for the arcane: open debates, quiet colloquia and long letters. All schools welcome.",
                body, WHEN_JS)


def works():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Works</h1>
<p class="voice">Treatises, instruments and maps, written and built by members of the Symposion.</p></section>
{ORN}
<section id="treatises" class="split">
<header><h2>Treatises</h2><p>Written in character, set as folios. Read them in the browser or take them with you.</p></header>
<div class="treatises">
<article class="work">
<img class="cover" src="../assets/covers/general-theory.jpg" width="150" height="212" alt="Title page of A General Theory of the Arcane">
<div><h3>A General Theory of the Arcane</h3>
<div class="meta">Magister Ael'tharyn Leywielder · ninety pages</div>
<p>Concerning the Weave of Possible Forms; or, an Inquiry into That upon Which the Art Acts.</p>
<div class="acts"><a class="btn" href="{DRIVE_GT}" rel="noopener">Read</a></div></div>
</article>
<article class="work">
<div class="cover typeset" role="img" aria-label="Title page of On Sound and Silence"><div><b>On Sound and Silence</b><br><i>A Treatise of the High Order</i></div></div>
<div><h3>On Sound and Silence</h3>
<div class="meta">Magister Ael'tharyn Leywielder · nine chapters</div>
<p>Being an inquiry into the nature of sound, the medium through which it passes, and the arcane means of its governance.</p>
<div class="acts"><a class="btn" href="{DRIVE_SS}" rel="noopener">Read</a></div></div>
</article>
</div>
</section>
<section class="split">
<header><h2>Instruments</h2><p>Works that are better shown than written.</p></header>
<div class="instruments">
<a class="inst" href="{AELT}/weave/projection/"><div><h3>The Projection</h3><p>How the Weave comes to be, in moving pictures, as shown at the table.</p></div><span class="go">Open</span></a>
<a class="inst" href="{AELT}/rheography/"><div><h3>The Leyline Rheography Project</h3><p>The board of readings: estimated ley lines, field readings, herbs and arcane resources that betray a line.</p></div><span class="go">Open</span></a>
<a class="inst" href="{AELT}/rheography/siegel/"><div><h3>The Sealed Register</h3><p>The exact places of the readings, for those who were given the word.</p></div><span class="go">Open</span></a>
<a class="inst" href="{AELT}/"><div><h3>The Leywielder Tablet</h3><p>Turn the rings to say what a working should do; the formula in the script of the Weave follows.</p></div><span class="go">Open</span></a>
</div>
</section>
<section class="split">
<header><h2>Out of character</h2></header>
<div><p class="measure soft small">Text, theory and setting of each work are by its author. Where prose was refined, pages were set or plates were drawn with artificial tools, the work says so in its own credits.</p></div>
</section>
"""
    return page("works/", "Works", "Treatises, instruments and maps of the Arcane Symposion.", body)


def gatherings():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Gatherings</h1>
<p class="voice">Dates and places are also posted in the announcements and as Discord events. Mark yourself interested and you will be reminded.</p></section>
{ORN}
<section class="split">
<header><h2>Announced</h2><p>All times are server time.</p></header>
<div class="ledger" data-upcoming>{gathering_entries("../")}</div>
</section>
<section class="split">
<header><h2>How we gather</h2></header>
<div class="ledger">
<div class="entry"><div class="when">Symposion</div><div><h3>The large evening</h3><p>An open debate on one topic, chosen by vote. Anyone may step forward and speak; everyone else is welcome to listen.</p></div></div>
<div class="entry"><div class="when">Colloquium</div><div><h3>The smaller circle</h3><p>A presenter and limited seats, for when a topic needs room to breathe.</p></div></div>
</div>
</section>
"""
    return page("gatherings/", "Gatherings", "Symposia and colloquia of the Arcane Symposion.", body, WHEN_JS)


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


def main():
    files = {"index.html": home(), "works/index.html": works(), "gatherings/index.html": gatherings(),
             "proceedings/index.html": proceedings(), "about/index.html": about()}
    for a in ACCOUNTS:
        files[f"proceedings/{a['slug']}/index.html"] = account(a)
    for rel, txt in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(txt, encoding="utf-8")
    print("\n".join(files))


if __name__ == "__main__":
    main()
