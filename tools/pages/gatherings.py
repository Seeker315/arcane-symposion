import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from common import *

TZ = ZoneInfo("Europe/Berlin")
# Ein Abend gilt drei Stunden nach Beginn als gehalten (wie im Skript).
RUNS = timedelta(hours=3)

# Zeiten in Serverzeit (Europe/Berlin). Neueste unten; die Anzeige sortiert selbst.
GATHERINGS = [
    dict(kind="Symposion", title="Symposion I: What Is Arcane Magic?",
         start="2026-11-27T20:00:00+01:00", place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         access="Open to all",
         text="The first evening put the oldest question to the circle. It is still open, which was rather the point.",
         account="proceedings/symposion-i/"),
    dict(kind="Colloquium", title="Colloquium I: The Leyline Rheography Project",
         start="2026-12-04T20:00:00+01:00", place="Dalaran",
         access="By invitation",
         text="Magister Ael'tharyn Leywielder presented the project to a small circle, hosted by the Silver Covenant.",
         account="proceedings/colloquium-i/"),
    dict(kind="Symposion", title="Symposion II: The Light, the Fel, and the Arcane",
         start="2026-12-05T20:00:00+01:00", place="The Wizard's Sanctum, Mage Quarter, Stormwind",
         access="Open to all",
         text="One power, or three? Some fifty came, priests, magi, a warlock and two druids among them, and the neat answer did not survive the evening.",
         account="proceedings/symposion-ii/"),
]


def build_now():
    """Build-Zeit; zum Testen per SYMPOSION_NOW (ISO-Zeit) überschreibbar."""
    v = os.environ.get("SYMPOSION_NOW")
    return datetime.fromisoformat(v) if v else datetime.now(TZ)


def _start(g):
    return datetime.fromisoformat(g["start"]).astimezone(TZ)


def is_held(g, now=None):
    return _start(g) + RUNS < (now or build_now())


def coming(now=None):
    return sorted((g for g in GATHERINGS if not is_held(g, now)), key=_start)


def held(now=None):
    return sorted((g for g in GATHERINGS if is_held(g, now)), key=_start, reverse=True)


def _day(d):
    return f"{d:%A} {d.day} {d:%B %Y}"


def _entry(g, up, past, hide=False):
    d = _start(g)
    small = e(g["kind"]) if past else f"{d:%H:%M}\u00a0CET, server\u00a0time"
    acc = (f' <a href="{up}{g["account"]}">Read the account</a>' if g.get("account") else "")
    return (f'<article class="entry{" past" if past else ""}" data-start="{g["start"]}" data-kind="{e(g["kind"])}"{" hidden" if hide else ""}>'
            f'<div class="when"><time datetime="{g["start"]}">{_day(d)}</time><small>{small}</small></div>'
            f'<div><h3>{e(g["title"])}</h3><p class="place">{e(g["place"])}<span class="access">{e(g["access"])}</span></p>'
            f'<p>{e(g["text"])}{acc}</p></div></article>')


def gathering_entries(up="", which="coming", limit=None, now=None):
    """Einträge als HTML. which: "coming" oder "held". Bei limit werden weitere
    kommende Termine verborgen mitgeschrieben, damit das Skript nachrücken kann."""
    if which == "held":
        return "\n".join(_entry(g, up, True) for g in held(now))
    return "\n".join(_entry(g, up, False, hide=limit is not None and i >= limit)
                     for i, g in enumerate(coming(now)))


def coming_block(up="", limit=None, now=None):
    """Liste der kommenden Termine samt Leerzustand; ohne Skript vom Build korrekt gesetzt."""
    items = gathering_entries(up, "coming", limit, now)
    has = bool(coming(now))
    return (f'<div class="coming" data-coming{f" data-max={limit}" if limit else ""}>'
            f'<div class="ledger"{"" if has else " hidden"}>{items}</div>'
            f'<div class="empty"{" hidden" if has else ""}><p>The next gathering is being chosen: its day, its form and its question.</p>'
            f'<p class="ooc">We vote on it together on <a href="{e(DISCORD)}" rel="noopener">Discord</a>.</p></div></div>')


# Nachträgliche Korrektur im Browser: seit dem Build vergangene Termine wandern zu
# "Held" (bzw. verschwinden auf der Startseite), "Tonight" / "Tomorrow" in Serverzeit.
WHEN_JS = """<script>
(()=>{const Z='Europe/Berlin',now=Date.now(),RUNS=3*36e5;
const ymd=d=>{const p=new Intl.DateTimeFormat('en-CA',{timeZone:Z,year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(d),g=t=>+p.find(x=>x.type===t).value;return Date.UTC(g('year'),g('month')-1,g('day'))};
const today=ymd(new Date(now)),H=document.querySelector('[data-held]');
document.querySelectorAll('[data-coming]').forEach(C=>{const L=C.querySelector('.ledger'),E=C.querySelector('.empty');
 [...L.querySelectorAll('.entry[data-start]')].forEach(el=>{const d=new Date(el.dataset.start),t=el.querySelector('time'),s=el.querySelector('small');
  if(d.getTime()+RUNS<now){if(H){el.classList.add('past');el.hidden=false;s.textContent=el.dataset.kind;H.prepend(el);H.hidden=false}else el.remove();return}
  const diff=Math.round((ymd(d)-today)/864e5);
  if(diff===0||diff===1){s.textContent=t.textContent.replace(/ \\d{4}$/,'')+' \\u00b7 '+s.textContent;t.textContent=diff?'Tomorrow':'Tonight'}});
 const max=+C.dataset.max||Infinity,left=[...L.querySelectorAll('.entry')];
 left.forEach((el,i)=>el.hidden=i>=max);L.hidden=!left.length;E.hidden=!!left.length;});
})();
</script>"""


def gatherings():
    hl = gathering_entries("../", "held")
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Gatherings</h1>
<p class="voice">Where and when the Symposion next sits.</p>
<p class="ooc measure intro-ooc">Every gathering is also a Discord event. Times are server time (CET). Just turn up in game; no sign-up is needed unless a gathering says otherwise. New here? Read <a href="../about/#first-evening">your first evening</a>.</p></section>
{ORN}
<section class="split">
<header><h2>Coming</h2><p>The next gatherings, soonest first.</p></header>
{coming_block("../")}
</section>
<section class="split">
<header><h2>Held</h2><p>Newest first. Where an account was written, it is linked.</p></header>
<div class="ledger" data-held{"" if hl else " hidden"}>{hl}</div>
</section>
<section class="split">
<header><h2>How we gather</h2><p>Two kinds of evening.</p></header>
<div class="ledger">
<div class="entry"><div class="when">Symposion</div><div><h3>The large evening</h3><p>An open debate on one question. Anyone may step forward and speak; everyone else is welcome to listen.</p><p class="ooc">The question is chosen by vote on Discord.</p></div></div>
<div class="entry"><div class="when">Colloquium</div><div><h3>The smaller circle</h3><p>One presenter and a few seats, for a topic that needs room to breathe.</p></div></div>
</div>
</section>
"""
    return page("gatherings/", "Gatherings",
                "Coming and past gatherings of the Arcane Symposion: open symposia and small colloquia, in Stormwind and Dalaran.",
                body, WHEN_JS, css="gatherings")


def files():
    return {"gatherings/index.html": gatherings()}
