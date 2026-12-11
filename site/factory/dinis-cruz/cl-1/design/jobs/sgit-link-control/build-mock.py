#!/usr/bin/env python3
"""Builds index.html (link control mock-up). Illustrative names and dates. Run from this folder."""
def row(kind, name, icon, state, cls=""):
    return f'<div class="frow"><span class="th {kind} t44" aria-hidden="true"></span><span class="fx"><b>{name}</b><span class="meta"><i class="si {cls}" aria-hidden="true">{icon}</i>{state}</span></span><span class="val2">&#8250;</span></div>'

def history(theme):
    return f'''<figure class="phone {theme}"><figcaption>History, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb"></span><span class="nb">Receive a link</span></div><h2 class="big">Transfers</h2><div class="search">Search</div>
<p class="sh">Working links</p><section class="card list">{row("vid", "holiday-video.mov", "&#128279;", "Works until Thu 18 Dec · 2 of 5 downloads", "acc")}
{row("doc", "contract-kitchen-14.pdf", "&#9201;", "Ends tomorrow at 21:04", "wrn")}</section>
<p class="sh">Ended and stopped</p><section class="card list">{row("img", "harbour.heic", "&#10005;", "Stopped by you, 11 Dec 22:50")}
{row("vid", "talk-rehearsal.mp4", "&#9719;", "Ended Wed 3 Dec")}</section>
<p class="sh">Received</p><section class="card list">{row("vid", "site-walkthrough.mov", "&#8595;", "Received 10 Dec from a link", "acc")}</section>
</div></figure>'''

def link(theme):
    def kv(a, b): return f'<div class="kv"><span>{a}</span><span class="val2">{b}</span></div>'
    return f'''<figure class="phone {theme}"><figcaption>Link page, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb">&#8249; Transfers</span><span class="nb"></span></div>
<div class="state"><i class="si acc big3" aria-hidden="true">&#128279;</i><h2>Works until Thu 18 Dec</h2><p class="meta">Sent 11 Dec, 21:04 · 2 of 5 downloads</p></div>
<section class="card"><div class="link">send.sgit.ai/open/#…k3Qw</div><div class="two"><span class="btn2">Copy</span><span class="btn2">Share</span></div>{kv("Show QR code", "&#8250;")}</section>
<section class="card list">{kv("Works until", "Thu 18 Dec, 21:04")}{kv("Downloads", "2 of 5")}<div class="kv"><span class="lnk">Extend by 7 days</span><span></span></div></section>
<p class="sh">The file</p><section class="card list"><div class="frow"><span class="th vid t44" aria-hidden="true"></span><span class="fx"><b>holiday-video.mov</b><span class="meta">310 MB (720p copy)</span></span><span class="val2">&#8250;</span></div></section>
<div class="dbtn">Stop the link now</div>
<section class="card list">{kv("Details", "&#8250;")}</section>
<p class="forget">Forget on this phone</p>
</div></figure>'''

T = "SGit link control, mock-up"
D = "Design mock-up for SGit's link control: every link's state in words, and one obvious way to stop it, in history and on its own page; light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-link-control/"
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
<link rel="stylesheet" href="../sgit-poc2-dashboard/dash.css">
<link rel="stylesheet" href="../sgit-lab-row/row.css">
<link rel="stylesheet" href="../sgit-files-home/files.css">
<link rel="stylesheet" href="../sgit-send-sheet/sheet.css">
<link rel="stylesheet" href="link.css">
</head>
<body>
<main>
<h1>SGit: link control</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design, from the client panel's first pass: every link's state in words, and one obvious way to stop it. <strong>Names and dates are illustrative; download counts, Extend and Stop are shown as they will be once the server supports them (spec section 7).</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{history("light")}{link("light")}{history("dark")}{link("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
