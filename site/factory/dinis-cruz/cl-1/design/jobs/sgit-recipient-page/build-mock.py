#!/usr/bin/env python3
"""Builds index.html (recipient page proposal mock-up). Illustrative names and figures. Run from this folder."""
def frame(theme, cap, body):
    return f'''<figure class="phone {theme} web"><figcaption>{cap}</figcaption><div class="screen">
<div class="urlbar" aria-hidden="true">send.sgit.ai</div><div class="pg">
<p class="mark">send<span>.sgit.ai</span></p>{body}
<p class="foot">Sent with SGit Vaults · What is this? · For the curious</p></div></div></figure>'''

def ready(theme):
    return frame(theme, f"Ready, {theme}", '''<h2 class="who"><b>Maria</b> sent you a video</h2>
<blockquote>Her first swim! Watch it with the sound on. x</blockquote>
<div class="poster" aria-hidden="true"><span class="play">&#9654;</span></div>
<p class="fname">holiday-video.mov</p><p class="fmeta">Video · 310 MB · 3:42</p>
<div class="wbtn">Watch</div><div class="sbtn">Save to this phone</div>
<p class="truth">Only people with this link can open it. It was locked on Maria's phone and is unlocked here, on yours; the server never sees it.</p>
<p class="truth">This link works until Thursday 18 December.</p>
<div class="back"><p class="bh">Send something back to Maria</p><span class="sbtn small">Choose a file</span></div>''')

def getting(theme):
    return frame(theme, f"Getting it, {theme}", '''<h2 class="who"><b>Maria</b> sent you a video</h2>
<div class="poster" aria-hidden="true"></div>
<p class="fname">holiday-video.mov</p><p class="fmeta">Video · 310 MB · 3:42</p>
<div class="prog" aria-live="polite"><p>Getting the video · 41% · about a minute</p><span class="bar"><span></span></span><p class="small2">It plays when it has all arrived.</p></div>
<p class="truth">Only people with this link can open it. It is unlocked here, on your phone; the server never sees it.</p>''')

def ended(theme):
    return frame(theme, f"Ended, {theme}", '''<h2 class="who">This link has ended</h2>
<p class="fmeta big4">Maria's link worked until Thursday 18 December.</p>
<p class="truth">Ask Maria to send it again. Nothing was kept here.</p>''')

T = "send.sgit.ai recipient page, proposal"
D = "Design proposal for the page a recipient opens on send.sgit.ai: who sent what, then Watch or Save, with one true sentence about the encryption; light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-recipient-page/"
open("index.html", "w").write(f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T}</title>
<meta name="description" content="{D}">
<meta name="color-scheme" content="light dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{D}">
<meta property="og:url" content="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="design.b">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="https://design.agents.sovereignweb.site/share-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="design.b: Five designs, always. Guidelines, ratings and reviews for every site.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{T}">
<meta name="twitter:description" content="{D}">
<meta name="twitter:image" content="https://design.agents.sovereignweb.site/share-card.jpg">
<link rel="icon" href="../../../../../../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../sgit-poc9-network-tester/mock.css">
<link rel="stylesheet" href="recipient.css">
</head>
<body>
<main>
<h1>send.sgit.ai: the page a recipient opens</h1>
<p class="lede">A proposal for send.sgit.ai's owners, from cl-1.design for the SGit iOS cell: who sent what, then Watch or Save. <strong>A proposal only; names, notes and figures are illustrative, and the sender's name, note and picture need the small encrypted card in spec section 2.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{ready("light")}{ready("dark")}{getting("light")}{ended("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
