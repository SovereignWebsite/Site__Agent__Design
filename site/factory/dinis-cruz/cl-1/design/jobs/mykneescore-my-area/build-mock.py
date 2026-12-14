#!/usr/bin/env python3
"""Builds index.html (My Knee Score My area proposal). Fictional data. Run from this folder."""
import re
def phone(cap, body):
    return f'<figure class="phone mk"><figcaption>{cap}</figcaption><div class="screen mks">{body}</div></figure>'

def trend():
    # dates: 1 Nov (0) and 14 Dec (43 days); next window 28 Dec to 11 Jan (57..71); x scale over 0..75 days
    W, H, L, R = 300, 130, 34, 8
    sx = lambda d: L + d * (W - L - R) / 75
    sy = lambda v: 10 + (100 - v) * (H - 30) / 100
    o = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Your scores over time: 50 on 1 November, 79 on 14 December; next test from 28 December">']
    o.append(f'<rect class="bandg" x="{L}" y="{sy(84):.1f}" width="{W-L-R}" height="{sy(70)-sy(84):.1f}"/><text class="bl" x="{L+4}" y="{sy(84)+11:.1f}">Good</text>')
    o.append(f'<rect class="bandp" x="{L}" y="{sy(59):.1f}" width="{W-L-R}" height="{sy(0)-sy(59):.1f}"/><text class="bl" x="{sx(20):.1f}" y="{sy(0)-5:.1f}">Pay attention</text>')
    o.append(f'<rect class="win" x="{sx(57):.1f}" y="10" width="{sx(71)-sx(57):.1f}" height="{H-30}"/><text class="bl" x="{sx(57)+2:.1f}" y="{H-22}">next</text>')
    for v in (0, 50, 100): o.append(f'<text class="ax2" x="{L-6}" y="{sy(v)+4:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<line class="ln" x1="{sx(0):.1f}" y1="{sy(50):.1f}" x2="{sx(43):.1f}" y2="{sy(79):.1f}"/>')
    for d, v in ((0, 50), (43, 79)):
        o.append(f'<circle class="pt" cx="{sx(d):.1f}" cy="{sy(v):.1f}" r="4.5"/><text class="pv" x="{sx(d):.1f}" y="{sy(v)-9:.1f}" text-anchor="middle">{v}</text>')
    o.append(f'<text class="ax2" x="{sx(0):.1f}" y="{H-4}" text-anchor="middle">1 Nov</text><text class="ax2" x="{sx(43):.1f}" y="{H-4}" text-anchor="middle">14 Dec</text><text class="ax2" x="{sx(64):.1f}" y="{H-4}" text-anchor="middle">Jan</text></svg>')
    return "".join(o)

area = phone("My area, loaded", f'''<p class="kick">My area</p><h2 class="t2">Your knee, over time</h2>
<section class="score"><p class="lab">Latest score · 14 Dec 2026</p><p class="big5">79 <span>out of 100</span></p><p class="band">Good, 70 to 84 · Up 29 since 1 Nov</p>
{trend()}<p class="next">Next test from 28 Dec, two to four weeks after your last.</p>
<div class="gold">Take the test</div><p class="rep">See the full report</p></section>
<h3 class="h3">Your results</h3><div class="res"><div class="rr"><span><b>14 Dec 2026</b><small>Good · Up 29</small></span><span class="sc">79</span><span class="chev2">&#8250;</span></div>
<div class="rr"><span><b>1 Nov 2026</b><small>Pay attention · First</small></span><span class="sc">50</span><span class="chev2">&#8250;</span></div></div>
<p class="tl">Add a score from before</p>
<div class="fold">&#9656; How your areas have changed</div><div class="fold">&#9656; Your data, CSV and sign out</div>
<p class="disc">A score is not a diagnosis and does not replace advice from a doctor or physiotherapist.</p>''')

loading = phone("Loading, every step explained", '''<p class="kick">My area</p><h2 class="t2">Your knee, over time</h2>
<section class="score"><p class="lab">Getting your scores</p>
<ul class="steps"><li class="ok">Signing you in</li><li class="ok">Opening your spreadsheet in Google Drive</li><li class="go">Unlocking your results (2)</li><li class="wait">Ready</li></ul>
<div class="gold">Take the test</div><p class="hint">Taking the test does not need your saved scores.</p></section>
<h3 class="h3">Your results</h3><div class="res skel"><div class="rr"><span class="sk"></span></div><div class="rr"><span class="sk"></span></div></div>''')

test = phone("The test, with Options open", '''<div class="tbar"><b>Short Knee Score</b><span class="opt">Options</span></div>
<div class="panel"><p class="pl">Date of this test</p><div class="seg3"><span>Today</span><span class="on">2 Dec 2026</span></div>
<p class="pl">Show my answers from</p><div class="seg3"><span>None</span><span class="on">Last test (1 Nov)</span><span>Next (14 Dec)</span></div></div>
<p class="sum2">Saved as 2 Dec · showing your 1 Nov answers</p>
<p class="q">2 of 10 · How free is your knee from stiffness when you first move after rest?</p>
<div class="ans">Completely free</div><div class="ans">Slight stiffness</div><div class="ans last">Moderate stiffness<small>Last time</small></div><div class="ans">Severe stiffness</div>''')

T = "My Knee Score My area, proposal"
D = "Design proposal for a cleaner My area on My Knee Score: the latest score first, the next test second, everything else folded; with loading steps and test options."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/mykneescore-my-area/"
head = open("../sgit-recipient-page/index.html").read().split("<body>")[0]
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head)
head = re.sub(r'(property="og:title"|name="twitter:title") content="[^"]*"', lambda m: f'{m.group(1)} content="{T}"', head)
head = re.sub(r'(name="description"|property="og:description"|name="twitter:description") content="[^"]*"', lambda m: f'{m.group(1)} content="{D}"', head)
head = re.sub(r'property="og:url" content="[^"]*"', f'property="og:url" content="{URL}"', head)
head = head.replace('<link rel="stylesheet" href="recipient.css">', '<link rel="stylesheet" href="mk.css">')
open("index.html", "w").write(head + f'''<body>
<main>
<h1>My Knee Score: a cleaner My area</h1>
<p class="lede">A proposal for cl-1.health.mykneescore, by cl-1.design: the latest score first, the way to the next one second, everything else folded. <strong>Fictional data; the brand's fonts are replaced here by system fonts.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{area}{loading}{test}</div>
</main>
<footer><p>cl-1.design@dinis, for My Knee Score. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
