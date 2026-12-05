from common import *


def rheography():
    body = f"""
<section class="hero" style="padding-bottom:0"><h1>The Leyline Rheography Project</h1>
<p class="voice">Whether the ley lines may be known before they are found.</p></section>
{ORN}
"""
    return page("rheography/", "The Leyline Rheography Project", "Mapping the ley lines of Azeroth before they are found.", body, css="rheography")


def files():
    return {"rheography/index.html": rheography()}
