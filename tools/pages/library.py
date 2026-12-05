from common import *

def library():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>Library</h1>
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
    return page("library/", "Library", "Treatises, instruments and maps of the Arcane Symposion.", body)


REDIRECT = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Library · The Arcane Symposion</title>
<meta http-equiv="refresh" content="0; url=../library/"><link rel="canonical" href="../library/"></head>
<body><p>The works now live in the <a href="../library/">Library</a>.</p></body></html>
"""


def files():
    return {"library/index.html": library(), "works/index.html": REDIRECT}
