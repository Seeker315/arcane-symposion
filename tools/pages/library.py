from common import *

DESC = ("The library of the Arcane Symposion: treatises written in character, "
        "the instruments built beside them, and how to add your own work.")


def library():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Library</h1>
<p class="voice">Treatises written in character, and the instruments built beside them, kept by author.</p></section>
{ORN}
<section id="authors" class="split">
<header><h2>Authors</h2><p>Those whose work stands on the shelf.</p></header>
<div>
<details class="author" id="leywielder">
<summary><span class="who"><h3 class="aname">Magister Ael'tharyn Leywielder</h3><span class="arole">Convener of the Symposion</span></span><span class="open-hint"><span class="when-closed">Show works</span><span class="when-open">Hide works</span><span class="mark" aria-hidden="true"></span></span></summary>
<div class="works-in">
<h4 class="kind">Treatises</h4>
<div class="treatises" id="treatises">
<article class="work">
<img class="cover" src="../assets/covers/general-theory.jpg" width="150" height="212" alt="Title page of A General Theory of the Arcane">
<div><h3>A General Theory of the Arcane</h3>
<p>Ael'tharyn's account of what magic acts upon: the Weave of every way a thing can be, and the tension that holds it. The theory behind the Projection and the Rheography.</p>
<div class="acts"><a class="btn" href="{DRIVE_GT}" rel="noopener">Read</a></div>
<p class="ooc">PDF on Google Drive, about 58 MB</p></div>
</article>
<article class="work">
<img class="cover" src="../assets/covers/sound-and-silence.jpg" width="150" height="212" alt="Title page of On Sound and Silence" loading="lazy">
<div><h3>On Sound and Silence</h3>
<p>Being an inquiry into the nature of sound, the medium through which it passes, and the arcane means of its governance.</p>
<div class="acts"><a class="btn" href="{DRIVE_SS}" rel="noopener">Read</a></div>
<p class="ooc">PDF on Google Drive, about 20 MB</p></div>
</article>
</div>
<h4 class="kind">Instruments</h4>
<div class="instruments">
<a class="inst" href="../rheography/"><div><h3>The Leyline Rheography Project</h3><p>The Projection and the board of readings now live with the project itself.</p></div><span class="go">Visit</span></a>
<a class="inst" href="{AELT}/" rel="noopener"><div><h3>The Leywielder Tablet</h3><p>Choose what a working should do, and the tablet writes its formula in the script of the Weave.</p><p class="ooc">opens on Ael'tharyn's own pages</p></div><span class="go">Open</span></a>
</div>
</div>
</details>
<p class="more-voices">More voices to come. The shelf has room.</p>
</div>
</section>
<section id="add" class="split">
<header><h2>Add your own work</h2><p>The shelf takes any member's writing.</p></header>
<div class="measure">
<p>Write it in character: a treatise, a field report, a letter to the Symposion. Send it in, and the Convener will give it a place on the shelf. Footnotes are welcome; so are dissenting ones.</p>
<p class="ooc">Share it in #publications on our <a href="{e(DISCORD)}" rel="noopener">Discord</a>, as a PDF or a link.</p>
</div>
</section>
<script>(function(){{function o(){{var h=location.hash.slice(1);if(!h)return;var t=document.getElementById(h);var d=t&&t.closest("details");if(d&&!d.open){{d.open=true;t.scrollIntoView();}}}}o();addEventListener("hashchange",o);}})();</script>
"""
    return page("library/", "Library", DESC, body, css="library")


REDIRECT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Library · The Arcane Symposion</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="../library/">
<script>location.replace("../library/"+location.search+location.hash)</script>
<meta http-equiv="refresh" content="0; url=../library/">
</head>
<body><p>The works now live in the <a href="../library/">Library</a>.</p></body></html>
"""


def files():
    return {"library/index.html": library(), "works/index.html": REDIRECT}
