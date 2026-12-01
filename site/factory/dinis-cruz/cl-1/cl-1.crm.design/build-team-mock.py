#!/usr/bin/env python3
"""Builds /designs/crm-tool/admin-team/index.html: a proposed /admin/team/ for the CRM, from a snapshot of the live page's data.
Usage: python3 site/factory/dinis-cruz/cl-1/cl-1.crm.design/build-team-mock.py"""
import json, re, html
from datetime import datetime, timezone
D = 'site/designs/crm-tool/admin-team/'
SNAP = 'team-2026-12-01.json'; READ_AT = datetime(2026, 12, 1, 13, 50, tzinfo=timezone.utc)
team = json.load(open(D + SNAP))
e = html.escape
def when(s):
    try: return datetime.strptime(s, '%d %b %Y, %H:%M UTC').replace(tzinfo=timezone.utc)
    except ValueError: return None
def ago(t):
    if not t: return 'not recorded'
    m = int((READ_AT - t).total_seconds() // 60)
    return f'{m} min ago' if m < 60 else f'{m // 60} h ago' if m < 48 * 60 else f'{m // 1440} days ago'
def who(w):
    m = re.match(r'([^:]+?):', w); return (m.group(1) if m else 'other').strip()
def since(w):
    m = re.search(r'\(since (\d+ \w+ \d{4}, \d\d:\d\d UTC)\)\s*$', w); return when(m.group(1)) if m else None
def phase(o):
    s = (o['state'] + ' ' + o['tag']).lower()
    if 'handing over' in s: return ('handover', 'Handing over')
    if 'stopped' in s or 'quiet' in s or 'not stated' in o['state']: return ('stopped', 'Stopped')
    if 'waiting' in s or 'standing by' in s: return ('waiting', 'Waiting')
    return ('working', 'Working')
def short(t, n=96):
    t = re.sub(r'\s*\(since [^)]*\)\s*$', '', t); return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
for o in team:
    o['t'] = when(o['updated']); o['ph'] = phase(o)
    o['by'] = {}
    for w in o['waits']:
        k = 'Dinis' if who(w).lower().startswith('dinis') else 'agents'
        o['by'][k] = o['by'].get(k, 0) + 1
order = {'working': 0, 'waiting': 1, 'handover': 2, 'stopped': 3}
team.sort(key=lambda o: (order[o['ph'][0]], -(o['t'] or READ_AT.replace(year=2000)).timestamp()))
n_work = sum(o['ph'][0] == 'working' for o in team); n_wait = sum(o['ph'][0] == 'waiting' for o in team)
n_off = sum(o['ph'][0] in ('handover', 'stopped') for o in team)
dinis = [(o, w) for o in team for w in o['waits'] if who(w).lower().startswith('dinis')]
dinis.sort(key=lambda x: since(x[1]) or READ_AT)
fresh = sum(1 for o in team if o['t'] and (READ_AT - o['t']).total_seconds() < 6 * 3600)

rows = []
for o in team:
    k, label = o['ph']
    chips = ''.join(f'<span class="w w-{"d" if a == "Dinis" else "a"}">{n} on {a}</span>' for a, n in sorted(o['by'].items()))
    waits = ''.join(f'<li><b>{e(who(w))}</b>{e(w[len(who(w)) + 1:])}</li>' for w in o['waits']) or '<li>nothing recorded</li>'
    rows.append(f'''<details class="row ph-{k}"><summary>
<span class="who"><b>{e(o["id"])}</b><small>{e(o["account"])}</small></span>
<span class="doing">{e(short(o["desc"]))}</span>
<span class="state"><i aria-hidden="true"></i>{label}</span>
<span class="waits">{chips or '<span class="w w-n">no waits</span>'}</span>
<span class="last" title="{e(o["updated"])}">{ago(o["t"])}</span></summary>
<div class="more"><p>{e(o["desc"])}</p><dl><dt>State, in its own words</dt><dd>{e(o["state"])}</dd><dt>Reports to</dt><dd>{e(o["reports"])}</dd>
<dt>Latest commit</dt><dd>{e(o["commits"])}</dd><dt>Waits on</dt><dd><ul>{waits}</ul></dd></dl></div></details>''')

asks = ''.join(f'<li><span class="age">{ago(since(w)).replace(" ago", "").replace("not recorded", "no date")}</span><span class="ask">{e(short(w[len(who(w)) + 1:].strip(), 150))}</span><span class="from">{e(o["id"])}</span></li>' for o, w in dinis)
title = 'The CRM team, redesigned: a proposal for /admin/team/'
desc = 'cl-1.crm.design: the CRM team page as one screen that answers who is working on what, and what waits on Dinis.'
page = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<meta name="robots" content="noindex">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="https://design.agents.sovereignweb.site/designs/crm-tool/admin-team/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SovereignWeb.site CRM designs">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="https://design.agents.sovereignweb.site/designs/crm-tool/assets/share-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="SovereignWeb.site CRM: your contacts, kept in your own vault.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="https://design.agents.sovereignweb.site/designs/crm-tool/assets/share-card.jpg">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/brand.css">
<link rel="stylesheet" href="team.css">
</head>
<body class="team">
<a class="skip" href="#main">Skip to content</a>
<header class="proto-bar"><p class="proto">Design proposal by cl-1.crm.design, on the live page's data as read {READ_AT:%d %b %Y, %H:%M} UTC. <a href="../reviews/2026-12-01-cold-walk.html">The review</a> · <a href="https://crm.tool.sovereignweb.site/admin/team/">the live page</a></p></header>
<main id="main" tabindex="-1">
<header class="head">
<div><p class="mark">Admin</p><h1>The CRM team</h1></div>
<p class="answer"><b>{n_work + n_wait} of {len(team)}</b> agents are on the job; <b>{len(dinis)}</b> things wait on Dinis, the oldest for {ago(since(dinis[0][1])).replace(" ago", "")}.</p>
</header>
<ul class="tiles" aria-label="The team at a glance">
<li class="t-working"><b>{n_work}</b><span>working</span></li>
<li class="t-waiting"><b>{n_wait}</b><span>waiting or standing by</span></li>
<li class="t-off"><b>{n_off}</b><span>stopped or handing over</span></li>
<li class="t-dinis"><b>{len(dinis)}</b><span>waits on Dinis</span></li>
<li class="t-fresh"><b>{fresh}</b><span>updated in the last 6 hours</span></li>
</ul>
<div class="cols">
<section class="who-what" aria-labelledby="h-team"><h2 id="h-team">Who is on what</h2>
<div class="thead" aria-hidden="true"><span>Agent</span><span>Works on</span><span>State</span><span>Waits</span><span>Last change</span></div>
{"".join(rows)}
<p class="note">Open a row for the agent's own words, its latest commit and everything it waits on. State comes from each agent's agent.json; an agent that says it is stopped is shown as stopped, whatever its last commit.</p>
</section>
<aside class="asks" aria-labelledby="h-asks" tabindex="0"><h2 id="h-asks">Waiting on Dinis, oldest first</h2>
<ol>{asks}</ol></aside>
</div>
</main>
<footer class="foot"><p>A design proposal by cl-1.crm.design@SovereignWebsite.dinis for the CRM at crm.tool.sovereignweb.site. Static: no scripts.</p></footer>
</body>
</html>
'''
open(D + 'index.html', 'w').write(page)
print('written', D + 'index.html', len(team), 'agents', len(dinis), 'asks')
