#!/usr/bin/env python3
"""Builds index.html (the lab row mock-up) from illustrative states. Run from this folder."""
def thumb(cells):
    o = ['<svg viewBox="0 0 72 54" width="72" height="54" aria-hidden="true"><rect class="tbg" width="72" height="54" rx="8"/>',
         '<defs><pattern id="st" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="4" class="crit"/><rect width="1.6" height="4" class="critd"/></pattern></defs>']
    x0, y0 = (72 - 69) / 2, (54 - 45) / 2
    for i, (cls, f) in enumerate(cells):
        x = x0 + (i % 6) * 12; y = y0 + (i // 6) * 12
        o.append(f'<rect class="track" x="{x}" y="{y}" width="9" height="9" rx="2"/>')
        if cls == "held": o.append(f'<rect fill="url(#st)" x="{x}" y="{y}" width="9" height="9" rx="2"/>')
        elif cls and f: o.append(f'<rect class="{cls} sq" x="{x}" y="{y+9-9*f:.1f}" width="9" height="{9*f:.1f}" rx="2"/>')
    o.append('</svg>')
    return "".join(o)

running = [("good", 1)] * 13 + [("warn", 1), ("good", 1), ("good", .5), ("held", 1), ("good", .2)] + [("", 0)] * 6
done = [("good", 1)] * 20 + [("warn", 1), ("good", 1), ("ser", 1), ("good", 1)]
idle = [("good", 1)] * 16 + [("", 0)] * 8

def art(name):
    return f'<div class="art" aria-hidden="true"><span>{name} art</span></div>'

def row(thumbhtml, title, icon, line, extra=""):
    return f'''<div class="lrow">{thumbhtml}<div class="lt"><b><span class="ico" aria-hidden="true">{icon}</span>{title}</b><span class="ln">{line}</span>{extra}</div><span class="chev" aria-hidden="true">&#8250;</span></div>'''

def phone(theme):
    lab_running = row(thumb(running), "Large file lab", "&#9879;",
        'Sending holiday-video.mov · 62% · <i class="pz" aria-hidden="true"></i>2 waiting', '<span class="pbar"><span></span></span>')
    variants = "".join([
        row(thumb(done), "Large file lab", "&#9879;", '<i class="ok" aria-hidden="true">&#10003;</i>Sent holiday-video.mov, 500 MiB in 4:12'),
        row(thumb(done), "Large file lab", "&#9879;", '<i class="bad" aria-hidden="true">!</i>Upload stopped at 62%: tap to see why'),
        row(thumb(idle), "Large file lab", "&#9879;", 'Last test: 72.8 Mbit/s up, 121.9 down (10 MiB, 4 in parallel)'),
        row(thumb(idle), "Large file lab", "&#9879;", 'Send large files, encrypted; test the network')])
    return f'''<figure class="phone {theme}"><figcaption>{theme.title()}</figcaption><div class="screen">
<div class="nav"><span class="nb"></span><b>sgit</b><span class="nb">Settings</span></div>
<section class="card list">{row(art("Gallery"), "Gallery", "&#9638;", "Vaults to show somebody")}
{row(art("Sign-ins"), "Sign-ins", "&#9919;", "What the app holds for GitHub and AWS")}
{lab_running}
{row(art("Settings"), "Settings", "&#9881;", "Servers, keys and the app")}</section>
<p class="ft">Vaults to show somebody, each opened in the web Vault inside the app. Sign-ins: what the app holds for GitHub and AWS. The large file lab: proofs of concept for sending large files, for the people building the app.</p>
<p class="sh">The lab row in its other states</p><section class="card list">{variants}</section>
</div></figure>'''

T = "SGit Vaults lab row, mock-up"
D = "Design mock-up for the Large file lab row on the SGit Vaults home screen: a live parts-grid thumbnail and a status line, light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-lab-row/"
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
<link rel="stylesheet" href="row.css">
</head>
<body>
<main>
<h1>SGit Vaults home: the Large file lab row</h1>
<p class="lede">A design proposal for cl-1.ios.sgit, by cl-1.design, fitted to VaultsView and SGSectionRow (work/sgit-app-lab-6, 3842d66). <strong>All figures are illustrative; the other rows' pictures are placeholders.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{phone("light")}{phone("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
