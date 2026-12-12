#!/usr/bin/env python3
"""Builds index.html (tab bar and Sent tab mock-up). Illustrative names and dates. Run from this folder."""
def row(kind, title, icon, state, cls="", extra=""):
    return f'<div class="frow"><span class="th {kind} t44" aria-hidden="true"></span><span class="fx"><b>{title}</b><span class="meta"><i class="si {cls}" aria-hidden="true">{icon}</i>{state}</span></span>{extra}</div>'

def tabs(active, badge=""):
    items = [("Files", "&#128193;"), ("Sent", "&#10148;"), ("Vaults", "&#128737;"), ("Lab", "&#9879;")]
    out = '<div class="tabs">'
    for n, s in items:
        b = f'<em class="badge">{badge}</em>' if n == "Sent" and badge else ""
        out += f'<span class="{"on" if n == active else ""}"><i aria-hidden="true">{s}{b}</i>{n}</span>'
    return out + '</div>'

def sent(theme):
    resume = '<span class="mini2">Resume</span>'
    return f'''<figure class="phone {theme}"><figcaption>Sent, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb"></span><span class="nb">&#9881;</span></div><h2 class="big">Sent</h2><div class="search">Search sent files and names</div>
<p class="sh">Working links</p><section class="card list">{row("vid", "Mum · holiday-video.mov", "&#128279;", "Works until Thu 18 Dec · downloaded once", "acc")}
{row("img", "Hale kitchen, December 2026", "&#9201;", "42 files · Ends tomorrow at 21:04", "wrn")}</section>
<p class="sh">Not finished</p><section class="card list">{row("vid", "talk-rehearsal.mp4", "&#9208;", "Sending stopped at 41%, can resume", "wrn", resume)}</section>
<p class="sh">Ended and stopped</p><section class="card list">{row("img", "harbour.heic", "&#10005;", "Stopped by you, 11 Dec 22:50")}
{row("doc", "contract-kitchen-14.pdf", "&#9719;", "Ended Wed 3 Dec")}<div class="kv"><span class="lnk">Show all (23)</span><span></span></div></section>
{tabs("Sent", "1")}</div></figure>'''

def files(theme):
    return f'''<figure class="phone {theme}"><figcaption>Files with a received file, {theme}</figcaption><div class="screen">
<div class="nav2"><span class="nb">Select</span><span class="nb">+ &#160; &#9881;</span></div><h2 class="big">Files</h2><div class="search">Search</div>
<p class="sh">Today</p><section class="card list">{row("vid", "site-walkthrough.mov", "&#8595;", "Received today · 412 MB · 1080p", "acc")}
{row("vid", "holiday-video.mov", "&#10148;", "Sent · 1.2 GB · 4K · 60 fps", "acc")}
{row("img", "harbour.heic", "", "4.1 MB · 4032 × 3024")}</section>
<p class="ft">1.8 GB used by 6 files · 41.2 GB free</p>
{tabs("Files", "1")}</div></figure>'''

T = "SGit tab bar and Sent tab, mock-up"
D = "Design mock-up for SGit's tab bar (Files, Sent, Vaults, and Lab for testers) and the Sent tab, with received files kept in Files; light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-tabs-sent/"
head = open("../sgit-link-control/index.html").read().split("<body>")[0]
head = head.replace("SGit link control, mock-up", T).replace("sgit-link-control/", "sgit-tabs-sent/")
import re
head = re.sub(r'content="Design mock-up for SGit\'s link control[^"]*"', f'content="{D}"', head)
head = head.replace('<link rel="stylesheet" href="link.css">', '<link rel="stylesheet" href="../sgit-link-control/link.css">\n<link rel="stylesheet" href="tabs.css">')
open("index.html", "w").write(head + f'''<body>
<main>
<h1>SGit: the tab bar and the Sent tab</h1>
<p class="lede">A design for cl-1.ios.sgit, by cl-1.design, after Dinis's "Tabs, bundle for now, and yes to the card" (as recorded by the lead). <strong>Names and dates are illustrative.</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{sent("light")}{files("light")}{sent("dark")}{files("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
