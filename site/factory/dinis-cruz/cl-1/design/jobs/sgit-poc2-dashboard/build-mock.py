#!/usr/bin/env python3
"""Builds index.html (the POC 2 dashboard mock-up) from illustrative figures. Run from this folder."""
import math, random
random.seed(7)
W = 326

# 100 parts: 62 sent, 4 moving, 2 waiting, 32 to do (2 of them ready). Attempts mostly 1.
parts = []
for i in range(100):
    if i < 62:
        a = 1
        if i in (5, 17, 18, 30, 41, 44, 50, 55, 58): a = 2
        if i in (18, 44): a = 3
        if i == 30: a = 4
        parts.append(("sent", a, 1))
    elif i < 66: parts.append(("moving", 2 if i == 63 else 1, [0.8, 0.35, 0.55, 0.15][i - 62]))
    elif i < 68: parts.append(("held", 3, 1))
    elif i < 70: parts.append(("ready", 0, 0))
    else: parts.append(("todo", 0, 0))

def grid():
    size, gap = 20, 3
    cols = (W + gap) // (size + gap)
    rows = math.ceil(len(parts) / cols)
    h = rows * (size + gap)
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="100 parts: 62 sent, 4 moving, 2 waiting, 32 to do; 9 needed a second try, 2 a third, 1 a fourth">',
         '<defs><pattern id="stripe" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" class="crit"/><rect width="2" height="5" class="critd"/></pattern></defs>']
    for i, (st, a, f) in enumerate(parts):
        x = (i % cols) * (size + gap); y = (i // cols) * (size + gap)
        o.append(f'<rect class="track" x="{x}" y="{y}" width="{size}" height="{size}" rx="3"/>')
        cls = {1: "good", 2: "warn", 3: "ser", 4: "crit"}.get(a, "")
        if st == "sent":
            o.append(f'<rect class="{cls} fillsq" x="{x}" y="{y}" width="{size}" height="{size}" rx="3"/>')
        elif st == "moving":
            fh = max(2, size * f)
            o.append(f'<rect class="{cls} fillsq" x="{x}" y="{y+size-fh:.1f}" width="{size}" height="{fh:.1f}" rx="3"/><rect class="ol-{cls}" x="{x+.75}" y="{y+.75}" width="{size-1.5}" height="{size-1.5}" rx="2.5"/>')
        elif st == "held":
            o.append(f'<rect fill="url(#stripe)" class="fillsq" x="{x}" y="{y}" width="{size}" height="{size}" rx="3"/>')
        elif st == "ready":
            o.append(f'<rect class="ol-ready" x="{x+.75}" y="{y+.75}" width="{size-1.5}" height="{size-1.5}" rx="2.5"/>')
    o.append('</svg>')
    return "".join(o)

def bar():
    counts = [("sent", 62), ("moving", 4), ("held", 2), ("todo", 32)]
    o = [f'<svg viewBox="0 0 {W} 14" width="{W}" height="14" role="img" aria-label="62 sent, 4 moving, 2 waiting, 32 to do">',
         f'<defs><clipPath id="pill"><rect width="{W}" height="14" rx="7"/></clipPath><pattern id="stripe2" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" class="crit"/><rect width="2" height="5" class="critd"/></pattern></defs><g clip-path="url(#pill)">']
    x = 0
    for k, n in counts:
        w = W * n / 100
        fill = 'fill="url(#stripe2)"' if k == "held" else f'class="b-{k}"'
        o.append(f'<rect {fill} x="{x:.1f}" y="0" width="{max(w-1,1):.1f}" height="14"/>')
        x += w
    o.append('</g></svg>')
    return "".join(o)

def spark():
    w, h = 214, 56
    vals = []
    v = 55
    for i in range(120):
        v += random.uniform(-6, 6)
        if 70 < i < 78: v = max(0, v - 18)
        if i == 79: v = 40
        v = min(90, max(0, v))
        vals.append(v)
    vals[-1] = 64.6
    sc = h / 100
    pts = [(i * w / 119, h - val * sc) for i, val in enumerate(vals)]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = line + f" L{w},{h} L0,{h} Z"
    avg = h - 58.3 * sc
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Speed over the last two minutes, around 55 Mbit/s, one dip to zero while parts waited; average 58.3">'
            f'<path class="area" d="{area}"/><line class="ref" x1="0" x2="{w}" y1="{avg:.1f}" y2="{avg:.1f}"/><path class="line" d="{line}"/></svg>')

def phone(theme):
    return f'''<figure class="phone {theme}"><figcaption>{theme.title()}</figcaption><div class="screen">
<div class="nav"><span class="nb">Lab</span><b>POC 2</b><span class="nb">Stop</span></div>
<p class="sh">Upload</p><section class="card dash">
<div class="head"><b class="hl">Sending holiday-video.mov</b><span class="pct">62%</span></div>
<p class="sub">312 MiB of 500 MiB</p>
{bar()}
<p class="counts"><b>62</b> sent · <b>4</b> moving · <span class="pause" aria-hidden="true"></span><b>2</b> waiting · <b>32</b> to do</p>
<div class="speed">{spark()}<div class="now"><b>64.6</b><span>Mbit/s now</span><span class="avg">avg 58.3</span></div></div>
<div class="tiles3"><div><b>3:12</b><span>elapsed</span></div><div><b>0:31</b><span>left</span></div><div><b>17:42</b><span>done at</span></div></div>
<div class="retry"><span class="ri" aria-hidden="true">&#8635;</span><span>Trying 2 waiting parts again in 12 s</span><span class="mini">Try now</span></div>
{grid()}
<ul class="legend2"><li><i class="k track"></i>to do</li><li><i class="k good"></i>1st try</li><li><i class="k warn"></i>2nd</li><li><i class="k ser"></i>3rd</li><li><i class="k crit"></i>4th+</li><li><i class="k striped"></i>waiting</li></ul>
<p class="last">part 66: 503 SlowDown, held; next try at 17:39:02</p>
</section></div></figure>'''

T = "SGit POC 2 transfer dashboard, mock-up"
D = "Design mock-up for SGit Vaults' large file lab, POC 2: a transfer dashboard and parts grid that read as movement and progress at a glance, light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-poc2-dashboard/"
page = f'''<!doctype html>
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
<link rel="stylesheet" href="dash.css">
</head>
<body>
<main>
<h1>SGit large file lab, POC 2: transfer dashboard</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design, fitted to LabTransferDashboard and LabPartsGrid in VoiceDebrief__App__iOS (v0.1.157). <strong>All figures are illustrative, not measurements.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{phone("light")}{phone("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
'''
open("index.html", "w").write(page)
print("index.html written")
