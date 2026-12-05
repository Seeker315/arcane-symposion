from common import *

DESC = ("The library of the Arcane Symposion: treatises written in character, "
        "the instruments built beside them, and how to add your own work.")


def library():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Library</h1>
<p class="voice">Treatises written in character, and the instruments built beside them. The shelf is mostly Ael'tharyn's for now. It need not stay that way.</p></section>
{ORN}
<section id="treatises" class="split">
<header><h2>Treatises</h2><p>Long arguments, written in character and set as folios.</p></header>
<div class="treatises">
<article class="work">
<img class="cover" src="../assets/covers/general-theory.jpg" width="150" height="212" alt="Title page of A General Theory of the Arcane">
<div><h3>A General Theory of the Arcane</h3>
<div class="meta">Magister Ael'tharyn Leywielder</div>
<p>Ael'tharyn's account of what magic acts upon: the Weave of every way a thing can be, and the tension that holds it. The theory behind the Projection and the Rheography.</p>
<div class="acts"><a class="btn" href="{DRIVE_GT}" rel="noopener">Read</a></div>
<p class="ooc">(( PDF on Google Drive, about 58 MB ))</p></div>
</article>
<article class="work">
<div class="cover typeset" role="img" aria-label="Title page of On Sound and Silence"><div class="tp"><b>On Sound<br>and Silence</b><span class="rule" aria-hidden="true"></span><i>A Treatise of the High Order</i><small>Ael'tharyn Leywielder</small></div></div>
<div><h3>On Sound and Silence</h3>
<div class="meta">Magister Ael'tharyn Leywielder</div>
<p>Being an inquiry into the nature of sound, the medium through which it passes, and the arcane means of its governance.</p>
<div class="acts"><a class="btn" href="{DRIVE_SS}" rel="noopener">Read</a></div>
<p class="ooc">(( PDF on Google Drive ))</p></div>
</article>
</div>
</section>
<section id="instruments" class="split">
<header><h2>Instruments</h2><p>Works that are better shown than written.</p></header>
<div class="instruments">
<a class="inst" href="../rheography/"><div><h3>The Leyline Rheography Project</h3><p>The Projection and the board of readings now live with the project itself.</p></div><span class="go">Visit</span></a>
<a class="inst" href="{AELT}/" rel="noopener"><div><h3>The Leywielder Tablet</h3><p>Choose what a working should do, and the tablet writes its formula in the script of the Weave.</p><p class="ooc">(( opens on Ael'tharyn's own pages ))</p></div><span class="go">Open</span></a>
</div>
</section>
<section id="add" class="split">
<header><h2>Add your own work</h2><p>The shelf takes any member's writing.</p></header>
<div class="measure">
<p>Write it in character: a treatise, a field report, a letter to the Symposion. Send it in, and the Convener will give it a place on the shelf. Footnotes are welcome; so are dissenting ones.</p>
<p class="ooc">(( Share it in #publications on our <a href="{e(DISCORD)}" rel="noopener">Discord</a>, as a PDF or a link. ))</p>
<p class="ooc">(( If AI tools helped with prose, layout or illustrations, say so in the work's credits, as ours do. ))</p>
</div>
</section>
<section class="split quiet-sec">
<header><h2>Out of character</h2></header>
<div><p class="ooc measure">(( Each work's text, theory and setting are its author's own. Where AI tools helped with prose, layout or illustrations, the work's credits say so. ))</p></div>
</section>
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
