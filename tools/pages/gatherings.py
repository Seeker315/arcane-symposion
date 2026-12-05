from common import *

# Zeiten in Serverzeit (Europe/Berlin).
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



def files():
    return {"gatherings/index.html": gatherings()}
