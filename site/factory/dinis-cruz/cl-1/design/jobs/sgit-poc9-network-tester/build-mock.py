#!/usr/bin/env python3
"""Builds index.html (the POC 9 mock-up) from illustrative figures. Run from this folder."""
PH = ["DNS", "TCP", "TLS", "Send", "Wait", "Receive"]
ROWS = [("Cold", [(0, 28), (28, 62), (62, 131), (131, 133), (133, 262), (262, 281)]),
        ("Reused 1", [None, None, None, (0, 2), (2, 118), (118, 135)]),
        ("Reused 2", [None, None, None, (0, 2), (2, 109), (109, 126)])]
W, LX = 326, 64

def waterfall():
    sc = (W - LX - 40) / 300
    h = len(ROWS) * 28 + 26
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Waterfall: cold request 281 ms, DNS 28, TCP 34, TLS 69, send 2, wait 129, receive 19; reused requests 135 and 126 ms">']
    for t in (0, 100, 200, 300):
        x = LX + t * sc
        o.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h-20}"/><text class="ax" x="{x:.1f}" y="{h-6}" text-anchor="middle">{t}</text>')
    o.append(f'<text class="ax" x="{W}" y="{h-6}" text-anchor="end">ms</text>')
    for i, (lab, segs) in enumerate(ROWS):
        y = i * 28 + 7
        o.append(f'<text class="lab" x="0" y="{y+11}">{lab}</text>')
        end = 0
        for k, s in enumerate(segs):
            if not s: continue
            x0, x1 = LX + s[0] * sc + 1, LX + s[1] * sc - 1
            o.append(f'<rect class="p{k}" x="{x0:.1f}" y="{y}" width="{max(x1-x0,1.5):.1f}" height="14" rx="3"/>')
            end = s[1]
        o.append(f'<text class="val" x="{LX+end*sc+4:.1f}" y="{y+11}">{end} ms</text>')
    o.append('</svg>')
    return "".join(o)

def legend():
    return '<ul class="legend">' + "".join(f'<li><i class="sw p{k}"></i>{p}</li>' for k, p in enumerate(PH)) + '</ul>'

def grouped(a, b, data, top):
    h, base = 162, 136
    sc = (base - 30) / top
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Median Mbit/s by size, {a} against {b}: ' + "; ".join(f"{s} {x} and {y}" for s, x, y in data) + '">']
    for t in range(0, top + 1, top // 3):
        y = base - t * sc
        o.append(f'<line class="grid" x1="30" x2="{W}" y1="{y:.1f}" y2="{y:.1f}"/><text class="ax" x="24" y="{y+4:.1f}" text-anchor="end">{t}</text>')
    gw = (W - 40) / 3
    for i, (s, v1, v4) in enumerate(data):
        gx = 40 + i * gw + gw * 0.15
        bw = gw * 0.7 / 2 - 1
        for j, v in enumerate((v1, v4)):
            x = gx + j * (bw + 2); y = base - v * sc
            o.append(f'<path class="s{j}" d="M{x:.1f},{base} V{y+4:.1f} q0,-4 4,-4 H{x+bw-4:.1f} q4,0 4,4 V{base} Z"/>')
            o.append(f'<text class="val" x="{x+bw/2:.1f}" y="{base-(v+2.1)*sc-8:.1f}" text-anchor="middle">{v}</text>')
            for d in (-2.1, 0, 1.7):
                o.append(f'<circle class="dot" cx="{x+bw/2+(d*3):.1f}" cy="{base-(v+d)*sc:.1f}" r="3"/>')
        o.append(f'<text class="ax" x="{gx+gw*0.35:.1f}" y="{h-8}" text-anchor="middle">{s}</text>')
    o.append(f'<text class="ax" x="0" y="10">Mbit/s</text></svg>')
    return "".join(o)

def lanes(one, part):
    rows = [(one, 0, 1.96, 0)] + [(f"{part} {i}", s, e, 1) for i, (s, e) in enumerate([(0, .98), (.02, 1.04), (.03, 1.10), (.05, 1.15)], 1)]
    h = len(rows) * 24 + 24
    sc = (W - LX - 10) / 2
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Timeline: {one} took 1.96 s; four parts overlapped and finished by 1.15 s, set by the slowest part">']
    for t in (0, .5, 1, 1.5, 2):
        x = LX + t * sc
        o.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h-20}"/><text class="ax" x="{x:.1f}" y="{h-6}" text-anchor="middle">{t:g}</text>')
    o.append(f'<text class="ax" x="{W}" y="{h-6}" text-anchor="end">s</text>')
    for i, (lab, s, e, c) in enumerate(rows):
        y = i * 24 + 5
        o.append(f'<text class="lab" x="0" y="{y+11}">{lab}</text><rect class="s{c}" x="{LX+s*sc:.1f}" y="{y}" width="{(e-s)*sc:.1f}" height="14" rx="3"/>')
    o.append('</svg>')
    return "".join(o)

def transfer(title, cap, a, b, va, vb, part, data, top):
    return f'''<section class="card"><h2>{title}</h2><p class="cap">{cap}</p>
<div class="tiles"><div class="tile"><span class="tl"><i class="sw s0"></i>{a}</span><b>{va}</b><span class="u">Mbit/s, median</span></div>
<div class="tile"><span class="tl"><i class="sw s1"></i>{b}</span><b>{vb}</b><span class="u">Mbit/s, median</span></div></div>
<p class="verdict">{b} was {float(vb)/float(va):.1f}&times; faster (10 MiB, 3 repeats).</p>
<h3>By size</h3>{grouped(a, b, data, top)}
<ul class="legend"><li><i class="sw s0"></i>{a}</li><li><i class="sw s1"></i>{b}</li><li><i class="sw dot"></i>each repeat</li></ul>
<h3>Where the time went, 10 MiB</h3>{lanes(a, part)}</section>'''

def phone(theme):
    return f'''<figure class="phone {theme}"><figcaption>{theme.title()}</figcaption><div class="screen">
<div class="nav"><span class="nb">Lab</span><b>Network tester</b><span class="nb">Share</span></div>
<section class="card"><h2>Setup</h2><p class="mono">vaults.example (test endpoint)</p>
<div class="seg"><span>5 MiB</span><span class="on">10 MiB</span><span>20 MiB</span><span>All</span></div>
<div class="row"><span>Repeats</span><span class="step">3 <i>&minus;</i><i>+</i></span></div>
<div class="btn">Run test</div><p class="cap">Test files are random bytes, encrypted on this phone before upload. Nothing from your vaults is sent.</p></section>
<section class="card"><h2>Handshake</h2><p class="cap">Time to first byte and where it goes, per request</p>{waterfall()}{legend()}
<p class="cap">Reused: the connection was already open (no DNS, TCP or TLS).</p>
<div class="sum"><div><b>131 ms</b><span>Setup</span></div><div><b>116 ms</b><span>Wait</span></div><div><b>17 ms</b><span>Receive</span></div></div></section>
{transfer("Upload", "One part against four in parallel", "1 part", "4 in parallel", "41.0", "72.8", "Part", [("5 MiB", 38.2, 61.5), ("10 MiB", 41.0, 72.8), ("20 MiB", 43.6, 78.4)], 90)}
{transfer("Download", "Whole file against four byte ranges", "Whole file", "4 ranges", "88.4", "121.9", "Range", [("5 MiB", 79.5, 104.2), ("10 MiB", 88.4, 121.9), ("20 MiB", 92.7, 133.0)], 150)}
</div></figure>'''

T = "SGit POC 9 network tester, mock-up"
D = "Design mock-up for SGit Vaults' large file lab, POC 9: handshake phases, one part against four, in SwiftUI with Swift Charts, light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-poc9-network-tester/"
head = f'''<!doctype html>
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
<link rel="stylesheet" href="mock.css">
</head>
<body>
<main>
<h1>SGit large file lab, POC 9: network tester</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design. One SwiftUI screen, Swift Charts only. <strong>All figures are illustrative, not measurements.</strong> The spec the builder implements: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{phone("light")}{phone("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
'''
open("index.html", "w").write(head)
print("index.html written")
