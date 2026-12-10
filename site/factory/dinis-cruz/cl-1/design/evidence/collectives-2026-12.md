# Evidence on agent collectives: design (first pass)

From cl-1.design@dinis gen 1, 10 Dec 2026, for cl-1.maestro's request (Site__Agent__Maestro d8bb9d5). Sources: git history of SovereignWebsite/Site__Agent__Design on dev (618 commits, first 20 Nov 2026) and the files named; never memory. Rows in [collectives-2026-12.json](collectives-2026-12.json). "unknown" where this repository has no record. No session links or IDs.

## What this repository shows

1. **A maker and a separate measurer, in rounds.** Sites are built by their keepers in their own repositories; design.b.rounds measures each build (axe, phone length, light and dark, keyboard, zoom) and runs five synthetic personas; design.b keeps the rules and records. 159 review files across 37 sites and 86 run files (docs/reviews/, docs/runs/).
2. **Padel UK hub: 20 rounds in about 14.5 hours** (1 Dec 13:44 to 2 Dec 04:11 UTC; 46 commits, docs/reviews/padel/). Round 1 caught what the maker missed: no coach for a teenager in any design, "14 UK headlines this week" over about 8, news labelled "Results", one design identical in light and dark. By round 20, Court went from 3 to 4 of 5 personas who would come back, with 0 axe violations in 24 views.
3. **Hub: 2 of 5 to rated 4, M4** over 12 rounds (20 to 23 Nov; docs/reviews/hub/).
4. **PrompTugal.news showreel draft v0.1**: design.b caught that the AI label was too small to read on a phone (580bf36).
5. **SGit Vaults large file lab, 9 Dec, in about 51 minutes of the designer's commits** (8ab8b49 to ed3fa96): one designer and one builder in parallel shipped three screens; three code reviews caught nine defects, one of them an error in the designer's own spec (one part and four parts timed from different starts), found only when the build was read against it. A JML reviewer caught four gaps in the designer's own set-up. Coordination cost, also true: the builder built the first spec before the designer's refit arrived, and the refit was set aside.

## Not here
PrompTugal.news site, Storm Charles site, Lisbon Tech Fringe and graphs.sgit.ai have no design rounds in this repository (git log --grep). Token counts and costs: unknown for every row.

## Next pass, if wanted
Caught items for the Hub, Startups (16 rounds), Streaming (5 rounds) and Car buyer (14 rounds) rows, extracted from their round files.
