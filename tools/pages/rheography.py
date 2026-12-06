from common import *


# Vorschau der Projektion: Klick spielt sie an Ort und Stelle ab (iframe, erst beim Klick geladen).
# Am Handy und ohne Skript führt der Link einfach zur Projektion.
STAGE_JS = """<script>(()=>{const st=document.getElementById('stage');if(!st)return;const a=st.querySelector('.rh-play');
a.addEventListener('click',ev=>{if(innerWidth<700)return;ev.preventDefault();const f=document.createElement('iframe');
f.src='projection/?show';f.title='The Projection';f.allow='fullscreen; autoplay';f.setAttribute('allowfullscreen','');
st.classList.add('on');st.replaceChildren(f);f.focus()})})();</script>"""


# Eigene Link-Vorschau (Bild aus tools/og/card.html, Karte R). Stand der Lesungen hier und im Bild nachziehen.
OG = {"image": "assets/og-rheography.jpg",
      "alt": "A globe of the Eastern Kingdoms and Kalimdor with the estimated ley lines between the Sunwell, Dalaran and Karazhan.",
      "desc": "Whether the ley lines may be known before they are found. Eleven readings from five regions so far, Kalimdor not yet read. Every reading sharpens the estimate."}


def rheography():
    body = f"""
<section class="hero rh-hero"><h1>The Leyline Rheography Project</h1>
<p class="voice">Whether the ley lines may be known before they are found.</p>
<p class="rh-by">Presented by Magister Ael'tharyn Leywielder at Colloquium I, Dalaran, 4 December 2026, hosted by the Silver Covenant.</p>
{ai_note("../", "rh-ai")}</section>
{ORN}
<section class="rh-proj" id="projection">
<header><h2>The Projection</h2><p>The argument of the colloquium, in moving pictures.</p></header>
<div class="rh-stage" id="stage">
<a class="rh-play" href="projection/" aria-label="Play the projection here"><img src="assets/projection-still.webp?v={v("rheography/assets/projection-still.webp")}" width="1280" height="720" loading="lazy" alt="The Weave as a lattice of light, folded and spread above a violet crystal, with the words of the fourth chapter beneath it"><span class="rh-playbtn" aria-hidden="true"><i></i></span></a>
</div>
<div class="rh-under">
<p class="measure">The Projection shows how the Weave takes shape from a single working, why it folds, and why a ley line is a consequence that can be reckoned rather than a mystery to be stumbled upon. It runs of itself, chapter by chapter, and hands the Weave to you at the end.</p>
<div class="rh-acts"><a class="btn" href="projection/" target="_blank" rel="noopener">Show the projection in full window</a></div>
<p class="ooc">About two minutes. Press F once it runs for full screen.</p>
</div>
</section>
<section class="split" id="board">
<header><h2>The Board of Readings</h2><p>The estimate against the ground.</p></header>
<div>
<p class="measure">The Board draws the estimated ley lines on a turning globe and marks each reading as it comes in. So far it holds eleven readings from five regions, all in the Eastern Kingdoms: Elwynn Forest, Duskwood, the Alterac Mountains, the Redridge Mountains and Stranglethorn Vale. Each stays a proposed location until a second reader finds the line at the same place. One reading near Stormwind has been double-checked so far. Kalimdor has not yet been read at all.</p>
<div class="rh-acts"><a class="btn" href="board/">Open the board</a></div>
</div>
</section>
<section class="rh-add" id="add">
<h2>How to add a reading</h2>
<p class="measure">A reading is a place in the world, written down so that someone else could stand on it. Every reading sharpens the estimate, and the ones far from any line drawn so far are worth the most. You need not be a mage.</p>
<div class="rh-ways">
<div><h3>What to look for</h3>
<p>Wherever you feel a line beneath you, note the place and what you sensed. If you cannot feel one, look for what gathers near it: herbs said to drink the arcane, such as mageroyal, fadeleaf or dreamfoil; arcane crystal, touched ore, the water of a moonwell. Old Highborne ruins and mage towers are worth a visit too, since nobody built them at random.</p></div>
<div><h3>Where to send it</h3>
<p>Write a letter in character to Magister Ael'tharyn Leywielder.</p>
<p class="ooc">Or post it in #letter-correspondence on <a href="{e(DISCORD)}" rel="noopener">our Discord</a>, or whisper Aeltharyn Leywielder in game. Either way, give the zone and the two numbers your map shows, in this form:</p>
<p class="rh-fmt">Zone, 12.3, 45.6</p></div>
</div>
</section>
<section class="split" id="register">
<header><h2>The Sealed Register</h2><p>Where the readings were taken.</p></header>
<div>
<p class="measure">The Board shows only courses, never where to dig. The exact places of the readings are kept in a register under seal.</p>
<p class="ooc">Opened with the word given in character at Colloquium I.</p>
<div class="rh-acts"><a class="btn quiet" href="board/siegel/">Open the register</a></div>
</div>
</section>
<section class="split" id="foundations">
<header><h2>Foundations and record</h2><p>The theory beneath, and the evening it began.</p></header>
<div>
<p class="measure">The project rests on <a href="../library/#treatises">A General Theory of the Arcane</a>, the Magister's account of the Weave and of the tension we call the arcane. What was said and asked on the evening is set down in <a href="../proceedings/colloquium-i/">the proceedings of Colloquium I</a>; the evenings to come are listed under <a href="../gatherings/">Gatherings</a>.</p>
</div>
</section>
"""
    return page("rheography/", "The Leyline Rheography Project",
                "Whether the ley lines may be known before they are found: the projection, the board of readings and the sealed register of the Leyline Rheography Project, and how to add a reading.",
                body, script=STAGE_JS, css="rheography", og=OG)


def files():
    return {"rheography/index.html": rheography()}
