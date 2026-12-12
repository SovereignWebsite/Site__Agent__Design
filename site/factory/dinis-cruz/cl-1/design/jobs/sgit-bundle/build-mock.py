#!/usr/bin/env python3
"""Builds index.html (job bundle mock-up: the send sheet in job mode and the recipient's page). Illustrative. Run from this folder."""
import re
def seg(items, on):
    return '<div class="seg2">' + "".join(f'<span class="{"on" if i == on else ""}"><b>{a}</b></span>' for i, a in enumerate(items)) + '</div>'

def sheet(theme):
    strip = "".join(f'<span class="th {k} t44" aria-hidden="true"></span>' for k in ["doc", "doc", "img", "img", "img"])
    kv = lambda a, b, c="val2": f'<div class="kv"><span>{a}</span><span class="{c}">{b}</span></div>'
    return f'''<figure class="phone {theme}"><figcaption>Send sheet, job mode, {theme}</figcaption><div class="screen sheet">
<div class="grab" aria-hidden="true"></div>
<div class="hdr"><span class="nb">Cancel</span><b>Send</b><span class="nb"></span></div>
<div class="strip">{strip}</div><div class="kv"><span class="meta">2 documents, 40 photos · 312 MB</span><span class="val2 lnk">Edit</span></div>
<section class="card list">{kv("Name", "Hale kitchen, December 2026", "val2 t1")}<p class="cap2 pad">Last time's name for Jo Hale; otherwise suggested from the dates.</p>{kv("For", "Jo Hale", "val2 t1")}{kv("Note", "Hi Jo, here's the signed contract…", "val2")}{kv("Your name", "Example Kitchens")}</section>
<p class="sh">For the whole job</p><section class="card list"><div class="kv"><span>Remove location and camera details</span><span class="tog on" aria-hidden="true"></span></div><div class="kv"><span>Send photos as JPEG</span><span class="tog on" aria-hidden="true"></span></div><div class="kv"><span>No previews</span><span class="tog off" aria-hidden="true"></span></div></section>
<section class="card"><div class="ln2"><i aria-hidden="true">&#8776;</i><span>On Wi-Fi: about <b>3 minutes</b></span></div></section>
<p class="sh">The link</p><section class="card"><p class="lbl">Works for</p>{seg(["1 day", "7 days", "14 days", "30 days"], 2)}<p class="cap2">Until Friday 26 December</p></section>
<div class="pin"><div class="btn">Send job · 42 files · 312 MB</div><p class="cap2 c">Encrypted on this phone. The server never sees the files.</p></div>
</div></figure>'''

def page(theme):
    docs = "".join(f'<div class="drow"><span class="pdf" aria-hidden="true">PDF</span><span class="fx"><b>{n}</b><span class="fmeta0">{m}</span></span><span class="lk">View</span></div>'
                   for n, m in [("Contract, Hale, signed.pdf", "PDF, 2 pages"), ("Appliance guarantees.pdf", "PDF, 14 pages")])
    grid = "".join('<span class="g" aria-hidden="true"></span>' for _ in range(9))
    return f'''<figure class="phone {theme} web"><figcaption>Recipient's page, {theme}</figcaption><div class="screen">
<div class="urlbar" aria-hidden="true">send.sgit.ai</div><div class="pg">
<h2 class="who"><b>Example Kitchens</b> sent you 42 files</h2><p class="job">Hale kitchen, December 2026</p>
<blockquote>Hi Jo, here's the signed contract and the photos of your finished kitchen. Any questions, ring me.</blockquote>
<p class="sum1">2 documents, 40 photos · 312 MB · works until Friday 26 December</p><div class="wbtn">Save all photos</div><div class="sbtn">Save the documents</div>
<p class="dh">Documents</p>{docs}
<p class="dh">Photos <span class="cnt">40</span></p><div class="grid">{grid}</div><p class="more">Show all 40</p>
<p class="truth">Available until Friday 26 December. Only people with this link can open it.</p>
<p class="foot">How this works · Sent securely with SGit</p></div></div></figure>'''

T = "SGit job bundle, mock-up"
D = "Design mock-up for sending a job of many files as one SGit bundle: the send sheet in job mode and the page the client opens; light and dark."
URL = "https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-1/design/jobs/sgit-bundle/"
head = open("../sgit-recipient-page/index.html").read().split("<body>")[0]
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head)
head = re.sub(r'(property="og:title"|name="twitter:title") content="[^"]*"', lambda m: f'{m.group(1)} content="{T}"', head)
head = re.sub(r'(name="description"|property="og:description"|name="twitter:description") content="[^"]*"', lambda m: f'{m.group(1)} content="{D}"', head)
head = re.sub(r'property="og:url" content="[^"]*"', f'property="og:url" content="{URL}"', head)
head = head.replace('<link rel="stylesheet" href="recipient.css">', '''<link rel="stylesheet" href="../sgit-poc2-dashboard/dash.css">
<link rel="stylesheet" href="../sgit-lab-row/row.css">
<link rel="stylesheet" href="../sgit-files-home/files.css">
<link rel="stylesheet" href="../sgit-send-sheet/sheet.css">
<link rel="stylesheet" href="../sgit-link-control/link.css">
<link rel="stylesheet" href="../sgit-recipient-page/recipient.css">
<link rel="stylesheet" href="bundle.css">''')
open("index.html", "w").write(head + f'''<body>
<main>
<h1>SGit: a job of many files, as one bundle</h1>
<p class="lede">A design for cl-1.ios.sgit, by cl-1.design, after Dinis's "bundle for now" (as recorded by the lead), in the shape the small business asked for, revised with UX round 2 and the lead's format. <strong>Names, notes and figures are illustrative; the recipient's page is a proposal for send.sgit.ai and needs the card's manifest (spec section 6).</strong> The spec: <a href="spec.md">spec.md</a>.</p>
<div class="phones">{sheet("light")}{page("light")}{sheet("dark")}{page("dark")}</div>
</main>
<footer><p>cl-1.design@dinis, for the SGit iOS cell. Source: Site__Agent__Design, site/factory/dinis-cruz/cl-1/design/.</p></footer>
</body>
</html>
''')
print("index.html written")
