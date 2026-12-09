#!/usr/bin/env python3
"""Builds index.html (the POC 9 mock-up) from illustrative figures. Run from this folder."""
PH = ["DNS", "TCP", "TLS", "Send", "Wait", "Receive"]
# Illustrative durations in ms per phase: dns, tcp, tls, send, wait, receive
HS = [("New 1", [28, 34, 69, 2, 129, 19], 281), ("New 2", [21, 31, 64, 1, 116, 17], 252),
      ("New 3", [24, 33, 66, 2, 121, 16], 264), ("Reused 4", [0, 0, 0, 2, 112, 17], 133), ("Reused 5", [0, 0, 0, 1, 107, 15], 125)]
W, LX = 326, 64

def stacked(rows, maxv, ticks, unit, aria, lx=LX, rh=28):
    sc = (W - lx - 46) / maxv
    h = len(rows) * rh + 26
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{aria}">']
    for t in ticks:
        x = lx + t * sc
        o.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h-20}"/><text class="ax" x="{x:.1f}" y="{h-6}" text-anchor="middle">{t:g}</text>')
    o.append(f'<text class="ax" x="{W}" y="{h-6}" text-anchor="end">{unit}</text>')
    for i, (lab, segs, total) in enumerate(rows):
        y = i * rh + 7
        o.append(f'<text class="lab" x="0" y="{y+11}">{lab}</text>')
        x = lx
        for k, d in enumerate(segs):
            if not d: continue
            w = d * sc
            o.append(f'<rect class="p{k}" x="{x+0.5:.1f}" y="{y}" width="{max(w-1,1.5):.1f}" height="14" rx="3"/>')
            x += w
        o.append(f'<text class="val" x="{x+4:.1f}" y="{y+11}">{total}</text>')
    o.append('</svg>')
    return "".join(o)

def legend():
    return '<ul class="legend">' + "".join(f'<li><i class="sw p{k}"></i>{p}</li>' for k, p in enumerate(PH)) + '</ul>'

def modes(rows, mlab, maxv):
    lx = 104; sc = (W - lx - 34) / maxv; rh = 28
    h = len(rows) * rh + 44
    o = [f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="Speed by mode: ' + "; ".join(f"{l} {v} Mbit/s" for l, v, c in rows) + f'; M-Lab {mlab} Mbit/s">']
    for t in range(0, maxv + 1, maxv // 4):
        x = lx + t * sc
        o.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="16" y2="{h-20}"/><text class="ax" x="{x:.1f}" y="{h-6}" text-anchor="middle">{t}</text>')
    rx = lx + mlab * sc
    o.append(f'<line class="ref" x1="{rx:.1f}" x2="{rx:.1f}" y1="14" y2="{h-20}"/><text class="ax" x="{rx:.1f}" y="10" text-anchor="middle">M-Lab {mlab}</text>')
    for i, (lab, v, c) in enumerate(rows):
        y = i * rh + 22
        o.append(f'<text class="lab" x="0" y="{y+11}">{lab}</text><rect class="{c}" x="{lx}" y="{y}" width="{v*sc:.1f}" height="14" rx="3"/><text class="val" x="{lx+v*sc+4:.1f}" y="{y+11}">{v}</text>')
    o.append('</svg>')
    return "".join(o)

def tiles(items):
    return f'<div class="tiles n{len(items)}">' + "".join(
        f'<div class="tile"><span class="tl"><i class="sw {c}"></i>{l}</span><b>{v}</b><span class="u">Mbit/s, {sz}</span></div>' for l, v, c, sz in items) + '</div>'

def phone(theme):
    up_parts = [("1 part", [0, 0, 0, 1210, 95, 3], "1.31 s")] + \
               [(f"Serial {i}", [0, 0, 0, d, 90, 3], f"{(d+93)/1000:.2f} s") for i, d in enumerate([1180, 1260, 1150, 1230], 1)] + \
               [(f"Parallel {i}", [0, 0, 0, d, 92, 3], f"{(d+95)/1000:.2f} s") for i, d in enumerate([2010, 2140, 2080, 2290], 1)]
    dn_parts = [("Whole", [0, 0, 0, 1, 88, 1810], "1.90 s")] + [(f"Range {i}", [0, 0, 0, 1, 90, d], f"{(d+91)/1000:.2f} s") for i, d in enumerate([1180, 1240, 1210, 1290], 1)]
    hs = stacked(HS, 300, (0, 100, 200, 300), "ms", "Handshakes: new connections about 250 to 280 ms, most of it TLS and wait; reused about 130 ms")
    upt = tiles([("1 part", "32.0", "s0", "5 MiB"), ("4 serial", "34.1", "s2", "20 MiB"), ("4 parallel", "64.6", "s1", "20 MiB")])
    upm = modes([("1 part", 32.0, "s0"), ("4 one at a time", 34.1, "s2"), ("4 in parallel", 64.6, "s1")], 41.3, 80)
    upp = stacked(up_parts, 2500, (0, 1000, 2000), "ms", "Upload parts: one at a time about 1.2 s each; in parallel about 2.1 s each, overlapping", lx=72, rh=22)
    dnt = tiles([("Whole", "88.4", "s0", "20 MiB"), ("4 ranges", "121.9", "s1", "20 MiB")])
    dnm = modes([("Whole", 88.4, "s0"), ("4 ranges", 121.9, "s1")], 104.7, 160)
    dnp = stacked(dn_parts, 2500, (0, 1000, 2000), "ms", "Download requests: whole 1.9 s; four ranges about 1.3 s each, in parallel", lx=72, rh=22)
    return f"""<figure class="phone {theme}"><figcaption>{theme.title()}</figcaption><div class="screen">
<div class="nav"><span class="nb">Lab</span><b>POC 9</b><span class="nb">Share</span></div>
<p class="sh">Test</p><section class="card"><div class="btn">Run every test</div>
<div class="minis"><span>Handshakes</span><span>Uploads</span><span>Downloads</span></div></section>
<p class="ft">Uploads send random bytes, encrypted, to the lab server as throwaway transfers that expire in an hour. Downloads reuse the last 20 MiB upload.</p>
<p class="sh">Handshakes</p><section class="card">{hs}{legend()}
<div class="sum"><div><b>131 ms</b><span>Setup</span></div><div><b>121 ms</b><span>Wait</span></div><div><b>17 ms</b><span>Receive</span></div></div>
<p class="cap">h2, 3 new and 2 reused connections</p></section>
<p class="ft">New: a fresh connection each time. Reused: the connection was already open, so no DNS, TCP or TLS.</p>
<p class="sh">Uploads</p><section class="card">{upt}
<p class="verdict">4 in parallel was 1.9&times; faster than one at a time.</p>
<h2>Speed by mode, Mbit/s</h2>{upm}
<h2>The parts</h2>{upp}</section>
<p class="ft">Each part is 5 MiB of encrypted random bytes. Speed is the whole upload's bytes over its wall time.</p>
<p class="sh">Downloads</p><section class="card">{dnt}
<p class="verdict">4 ranges was 1.4&times; faster than the whole file.</p>
<h2>Speed by mode, Mbit/s</h2>{dnm}
<h2>The requests</h2>{dnp}</section>
<p class="sh">M-Lab speed test (opt in, every time)</p><section class="card"><div class="sum top0"><div><b>104.7</b><span>Download, Mbit/s</span></div><div><b>41.3</b><span>Upload, Mbit/s</span></div><div><b>14 ms</b><span>Round trip</span></div></div>
<p class="cap">Shown as the reference lines above. Consent toggle and copy as today.</p></section>
</div></figure>"""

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
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design, fitted to LabSpeedView in VoiceDebrief__App__iOS (v0.1.157). Swift Charts only. <strong>All figures are illustrative, not measurements.</strong> The spec the builder implements: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{phone("light")}{phone("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
'''
open("index.html", "w").write(head)
print("index.html written")
