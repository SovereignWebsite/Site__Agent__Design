#!/usr/bin/env python3
"""Builds index.html (send sheet mock-up). Illustrative names and figures. Run from this folder."""
def line(icon, text, cls=""):
    return f'<div class="ln2 {cls}"><i aria-hidden="true">{icon}</i><span>{text}</span></div>'

def seg(items, on):
    return '<div class="seg2">' + "".join(f'<span class="{"on" if i == on else ""}"><b>{a}</b><small>{b}</small></span>' for i, (a, b) in enumerate(items)) + '</div>'

def sheet(theme, mobile):
    what = (line("&#8776;", "On Wi-Fi: about <b>25 minutes</b>") if not mobile else line("&#8645;", "On mobile data: uses about <b>310 MB</b>")) + \
        line("&#128274;", "You can lock the phone: it keeps sending") + \
        (line("&#9888;", "If it stops for more than an hour, it starts again. Stay on Wi-Fi and plugged in.", "lnwarn") if not mobile else "")
    smaller = seg([("Original", "2.0 GB · 25 min"), ("1080p", "610 MB · 8 min"), ("720p", "310 MB · 4 min"), ("Sound", "6 MB")], 2 if mobile else 0)
    mob = '<p class="sh">On mobile data</p><section class="card">' + seg([("Send now", ""), ("Wait for Wi-Fi", "")], 0) + '</section>' if mobile else ""
    button = "Send smaller copy · 310 MB" if mobile else "Send 2.0 GB"
    return f'''<figure class="phone {theme}"><figcaption>Send sheet, {theme}{", on mobile data" if mobile else ", on Wi-Fi"}</figcaption><div class="screen sheet">
<div class="grab" aria-hidden="true"></div>
<div class="hdr"><span class="th vid" aria-hidden="true"></span><span class="fx"><b>IMG_4821.MOV</b><span class="meta">2.0 GB · 3:42</span></span><span class="nb">Cancel</span></div>
<section class="card">{what}</section>
<p class="sh">Send a smaller copy?</p><section class="card">{smaller}<p class="cap2">About, from the video's own estimate and this phone's last upload.</p></section>
{mob}
<p class="sh">The link</p><section class="card"><p class="lbl">Works for</p>{seg([("1 day", ""), ("7 days", ""), ("30 days", "")], 1)}<p class="cap2">Until Thursday 18 December</p>
<div class="kv"><span>Downloads</span><span class="val2 lnk">Unlimited &#8597;</span></div></section>
<p class="sh">Privacy</p><section class="card"><div class="kv"><span>Remove location and camera details</span><span class="tog on" aria-hidden="true"></span></div></section>
<section class="card"><div class="kv"><span>Advanced</span><span class="val2">&#8250;</span></div></section>
<div class="pin"><div class="btn">{button}</div><p class="cap2 c">Encrypted on this phone. The server never sees the file.</p></div>
</div></figure>'''

def sent(theme):
    return f'''<figure class="phone {theme}"><figcaption>Sent, {theme}</figcaption><div class="screen sheet">
<div class="grab" aria-hidden="true"></div>
<div class="done"><span class="okbig" aria-hidden="true">&#10003;</span><h2>Sent</h2><p class="meta">IMG_4821.MOV · 310 MB (720p copy)</p></div>
<section class="card"><div class="link">send.sgit.ai/open/#…k3Qw</div><div class="two"><span class="btn2">Copy</span><span class="btn2">Share</span></div>
<div class="kv"><span>Show QR code</span><span class="val2">&#8250;</span></div></section>
<section class="card"><div class="kv"><span>Works until</span><span class="val2">Thu 18 Dec</span></div><div class="kv"><span>Downloads</span><span class="val2">Unlimited</span></div>
<div class="kv"><span class="stop">Stop the link now</span><span class="val2 soon">Coming: needs the server</span></div></section>
</div></figure>'''

T = "SGit send sheet, mock-up"
D = "Design mock-up for SGit's send sheet: size, time and data up front, a smaller copy offered, how long the link works, one button; light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-send-sheet/"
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
<link rel="stylesheet" href="sheet.css">
</head>
<body>
<main>
<h1>SGit: the send sheet</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design, from the client panel's first pass: say what will happen, then one button. <strong>Names, sizes and times are illustrative.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{sheet("light", False)}{sent("light")}{sheet("dark", True)}{sent("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
