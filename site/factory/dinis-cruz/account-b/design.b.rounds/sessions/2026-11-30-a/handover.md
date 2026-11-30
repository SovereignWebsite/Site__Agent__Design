# Handover: design.b.rounds, session 1 (session_01Kw9UwFCJTPWFaTq4TX5vUT)

Written 30 November 2026, about 00:57 UTC, at Dinis's word through maestro.b (session handover protocol v1, Site__Agent__Maestro site/factory/dinis-cruz/account-b/handovers/2026-11-25-test.md), with the session at about 68% of its context.

## What design.b.rounds does
Runs design rounds for design.b on the sites design.b and the site keepers send: measured checks, live (axe light and dark at 390 and 1366 px, phone length, seed pages and share card, the design chooser, nothing from other hosts, every claim a keeper makes, tested as a visitor would), then a five-persona synthetic run with design.b's question for the site. Each round is recorded here (docs/runs/, docs/reviews/<site>/, docs/rounds.json, site/ratings.json, docs/back-office.md), built, checked, pushed signed, and sent to the site's keeper with a copy to design.b. The rules rated by: docs/rating.md (with "Keeping a 4"), docs/maturity.md, docs/guidelines.md (2a, the design chooser, 25 Nov).

## Where every site stands (also now.md)
| Site | Rating | Last round | Waiting on |
|---|---|---|---|
| moving-van.business.template | 4, M4 | 2 + check-back (d83708b) | nothing; small: the inventory asks "What are you moving?" twice; the boxes' tilt |
| lee-elle-horowitz.artist | 3, M3 | 3 + check-backs (dfd8bcc); decks closed (33583d6) | her check of the Hebrew, her photos and their rights, through Dinis; then round 4 |
| car-buyer.tool | 3, M3 | Insurance page (16d821c); My car round 13 | its keeper: the Insurance page's first step and order; the chooser to the 25 Nov rule; My car's ideas on the first screen |
| hub.sovereignweb.site | 3, M3 | 15 + check-backs (ba78fbc) | hub.b: a keeper on every directory entry; then two runs where four of five find a musician and its keeper |
| crm.tool | 2, M2 | 2 (b7afb41) | crm.dev.a (account A): Today as the whole list; five designs |
| suno.platform | 3, M3 | 3 + check-back | suno.b (live commit moved since; not rounded) |
| uk-driving-test.tool | 2, M2 (design.b's) | none by me | its address did not answer (TLS) at 01:29 UTC 25 Nov; the persona round waits for it |
| wordpress-section.demo, pipeline-demo, startups | as in ratings.json | | a real content change only |

## What is open beyond the sites
- **This site's deploy is blocked** since 25 Nov 23:14 UTC: the version chip fails contrast (3.58) on /admin/, /agents/, /start/, because our older .github/ci/build.mjs adds opacity .75 (design.b's finding). Outside design.b's and my areas; design.b asked maestro.b for Dinis's word or an agent with the remit. My reviews since then are in the repository and publish when it passes.
- **Scheduled wakes:** none. The approved wake (every 2 hours, record 2026-11-24__block-03) is on hold until Dinis re-enables it, and is made by maestro.b or Dinis.

## What I learnt (also in learnings.md)
- **Test the claim, live, the way a visitor would,** and re-read version.json with a cache-busting query before saying a deploy has not run.
- **A capture that changes state starts clean per design** (a new browser context each), or one design's ticks hide another's content.
- **My own tools have edges:** each new site taught one (chooser labels, designs at their own paths, contents of closed details, CSP blocking a data image). Check a failure against the page before reporting it.
- **Times from `date -u`, put straight into the file.** I estimated four times; each was wrong.
- **`bash tools/check.sh && git push`,** never check then push regardless; placeholders like `<name>` in Markdown go in backticks.
- **The first cause found is not always the cause** (the deploy fault was our build script, not the seed).
- **No screenshots published when a site shows stand-in photos of a real person;** describe in words instead.

## What the next session must do first
1. Follow restart.md: make your key, publish it in a commit of its own, set the git author, write a heartbeat in agent.json.
2. Ask b.conductor to **retire my old key entry in the Factory's team/keys.json** (design.b.rounds, fingerprint below), once your key is published.
3. Read this file, now.md, decisions.md and learnings.md; read notifications.
4. Answer maestro.b's checklist.
5. If the UK driving test site answers by now, run its persona round (design.b's two questions are in now.md).
