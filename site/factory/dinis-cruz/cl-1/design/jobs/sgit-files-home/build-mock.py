#!/usr/bin/env python3
"""Builds index.html (files home and file page mock-up). Illustrative names and figures. Run from this folder."""
def thumb(kind, dur=""):
    badge = f'<span class="dur">{dur}</span>' if dur else ""
    return f'<span class="th {kind}" aria-hidden="true">{badge}</span>'

def frow(kind, name, meta, status="", dur="", extra=""):
    st = f'<span class="st">{status}</span>' if status else ""
    return f'<div class="frow">{thumb(kind, dur)}<span class="fx"><b>{name}</b><span class="meta">{meta}</span>{extra}</span>{st}</div>'

def tabs(active):
    items = [("Files", "&#128193;"), ("Transfers", "&#8645;"), ("Vaults", "&#128737;"), ("Lab", "&#9879;")]
    return '<nav class="tabs" aria-label="Tabs (mock)">' + "".join(f'<span class="{"on" if n == active else ""}"><i aria-hidden="true">{s}</i>{n}</span>' for n, s in items) + '</nav>'

def home(theme):
    motion = ('<div class="motion"><span class="mini" aria-hidden="true"></span><span class="fx"><b>Sending holiday-video.mov</b>'
              '<span class="pbar"><span></span></span><span class="meta">62% · 312 MiB of 500 MiB · 0:31 left</span></span></div>')
    copying = frow("vid", "IMG_4821.MOV", "Getting the original from Photos · 0:09", "", "", '<span class="pbar ind"><span></span></span>')
    return f'''<figure class="phone {theme}"><figcaption>Files, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb">Select</span><span class="nb plus">+</span></div><h2 class="big">Files</h2>
<div class="search">Search</div>
<p class="sh">In motion</p><section class="card list">{motion}</section>
<p class="sh">Today</p><section class="card list">{copying}
{frow("vid", "holiday-video.mov", "1.2 GB · 4K · 60 fps", '<i class="ic">&#10148;</i>Sent', "4:12")}
{frow("img", "harbour.heic", "4.1 MB · 4032 × 3024")}</section>
<p class="sh">This week</p><section class="card list">{frow("vid", "talk-rehearsal.mp4", "642 MB · 1080p · 30 fps", '<i class="ic">&#8595;</i>Received', "18:40")}
{frow("doc", "slides.pdf", "8.3 MB")}</section>
<p class="ft">1.8 GB used by 6 files · 41.2 GB free</p>
{tabs("Files")}</div></figure>'''

def page(theme):
    def v(n, val): return f'<div class="kv"><span>{n}</span><span class="val2">{val}</span></div>'
    return f'''<figure class="phone {theme}"><figcaption>File page, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb">&#8249; Files</span><span class="nb">Share · More</span></div>
<div class="preview" aria-hidden="true"><span class="play">&#9654;</span><span class="dur big2">4:12</span></div>
<h2 class="ttl">holiday-video<span class="ext">.mov</span></h2><p class="meta">1.2 GB · 4K · 60 fps · 4:12</p>
<div class="btn">&#128274; Send encrypted</div>
<div class="acts"><span><i aria-hidden="true">&#9986;</i>Trim</span><span><i aria-hidden="true">&#8600;</i>Smaller</span><span><i aria-hidden="true">&#10077;</i>Transcript</span></div>
<p class="sh">Sent and received</p><section class="card list"><div class="kv"><span><i class="ic">&#10148;</i>Sent 11 Dec, 21:04</span><span class="val2 lnk">Link and QR &#8250;</span></div></section>
<p class="sh">Video</p><section class="card list">{v("Duration", "4:12")}{v("Resolution", "3840 × 2160, 4K")}{v("Frame rate", "60 fps")}{v("Video codec", "HEVC, 10-bit HDR")}{v("Audio", "AAC, 48 kHz, stereo")}{v("Bit rate", "38.4 Mbit/s")}</section>
<p class="sh">File</p><section class="card list">{v("Size", "1.2 GB")}{v("Added", "11 Dec, from Photos (original)")}{v("Created", "8 Dec, 17:22")}</section>
<p class="sh">Integrity</p><section class="card list"><div class="kv"><span class="hash">sha256 9f2c41…a07be3</span><span class="val2 lnk">Copy</span></div></section>
<section class="card list"><div class="del">Delete from this phone</div></section>
{tabs("Files")}</div></figure>'''

T = "SGit files home and file page, mock-up"
D = "Design mock-up for SGit's file-sharing home: your files first, transfers in motion above them, and a file page with preview, details and actions, light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-files-home/"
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
<link rel="stylesheet" href="files.css">
</head>
<body>
<main>
<h1>SGit: your files first</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design: the home of the app becomes your files, with transfers in motion above them, and each file gets its own page. <strong>Names, figures and pictures are illustrative placeholders.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{home("light")}{page("light")}{home("dark")}{page("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
