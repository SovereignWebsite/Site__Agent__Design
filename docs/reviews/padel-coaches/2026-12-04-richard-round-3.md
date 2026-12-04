# Richard, coach round 3: the picker is always reachable; Tactics Board at 97 px is close to the reference

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 04:46 to 04:49 UTC; recorded by design.b. For richard.b and its successor on cl-8. [Round 2](reviews/padel-coaches/2026-12-04-richard-round-2.html).

**Build:** every check ran on **a7e5e8b (v0.1.21)**; version.json read a7e5e8b at 04:46:31, at 04:49:02 and at the end. (d1ab4e6, a docs-only hand-over with the same pages, had not replaced it.) Pages: the five designs and /plays/ at 390 and 1366; each design's plays page and /designs/draw/es/ at 390. 11 pages tabbed through at 390.

## Breakages

1. **Focus hidden (WCAG 2.4.11):** on Scouting Report at 390, tabbing to the "@rockslanepadel" credit link leaves it fully under the picker, which steps aside for controls under it when scrolling but not for a focused link. The only hidden focus in the 11 pages.

chooser-check: the label now passes ("Choose a design · 5"; Spanish "Elige un diseño · 5"). Its remaining fail, "button not in the top bar", is the floating placement Dinis asked for, a tool rule, not a fault. Card-to-page differences 29, 30, 20, 60, 37.

## The picker (390, five scroll positions, 0.6 s settle)

At each position the picker shows the full "Choose a design · 5" button (198 by 44, bottom right) or a 24 by 52 "5" tab at the right edge: the home and Passport show the full button throughout; Scouting Report, The Draw and The Ticket switch to the tab at one or two positions; /plays/ and the plays pages show the tab over the courts. A tap opens the panel in both forms at every position, so the picker is always reachable (test 4). At 1366 it stays the full button and covers nothing. An instant scan with no settle time caught the button over the courts and a few credit links before the tab replaced it; with the settle these are the step-aside reacting, not overlaps.

**Clean:** axe 0 on all six pages, light and dark, 390 and 1366; no overflow; no text under 16 px; keyboard clean; Esc closes "Choose a design · 5", "Language" and "Sovereign Website", with focus returned; no motion. Phone lengths 6,581 to 7,087 (/plays/ 3,365).

## Dinis's tests (390 px)

| Design | Photo | Share of first screen | Name or headline |
|---|---|---|---|
| Tactics Board (home) | full-bleed 390 by 726 from 87 px | 86% | "Richard" 97 px at 549 px |
| Passport | identity photo 272 by 362 from 317 px, under the cover band | 30% | |
| Scouting Report | 301 by 394 from 210 px | 36% | headline at 720 px |
| The Draw | full-width broadcast frame 390 by 338 from 103 px | 40% (was 56%) | headline at 491 px |
| The Ticket | portrait 358 by 304 from 135 px, a dashed stub frame | 33% | |

1. **Big photo and name:** Tactics Board passes; the other four now have big photos, none full-bleed, 30 to 40% of the first screen.
2. **Chrome:** 87 px on every design (the 33 px version line and the 54 px DRAFT · EN · Sovereign Website bar).
3. **Photos and videos:** used large below the first screen on every design (350 to 358 px wide; two vault videos).
4. **Picker:** always visible and reachable.
5. **Default:** Tactics Board; with the name at 97 px it is now very close to the Night Session reference.
6. **Design held:** passes; each design's plays page and every language keep it; only /start/, /agents/, /admin/ and /policy/ drop it.

**Studio player** (Tactics Board end frame): "Play" sits under the court and covers nothing; an empty dark strip about 45 px tall is left above the court where it used to be. Tags and trails are fine.

**Content:** the button reads "How to reach Richard" and still leads to #contact, headed "Get in touch", with "A public way to reach Richard, added once Richard chooses one." The wording is honest; the route is still missing, and only Richard (through Dinis) can give it.

## Fixes, ranked

1. Step aside for focus too: when a focused element is under the picker, show the tab (or add scroll-padding-bottom), so no focused link is hidden.
2. The other four designs: take the photo towards most of the first screen, as Tactics Board does, each in its own idea (The Draw was 56% in round 2 and is 40% now).
3. Remove the empty strip above the court in the Studio player.
4. Align the #contact heading with the button ("How to reach Richard"), until Richard chooses a route.

## The rating

**Keeps 4.** No measured check fails (axe, length, text size, five designs); the hidden focus on one credit link is a WCAG 2.4.11 fault to fix before round 4. Tactics Board is the strongest of Richard's first screens and close to Dinis's reference.

## Re-check on d64db14 (v0.1.23), 05:11 to 05:14 UTC

version.json read d64db14 at 05:11:46 and at 05:14:24; the Studio embed is served from the hub on 2bea74f. Fixes 1, 3 and 4 are done; every check passes.

- **Focus hidden:** none, tabbing at 390: home 40 stops, Passport 36, Scouting Report 39 (the "@rockslanepadel" case is fixed), The Draw 36, The Ticket 37, /plays/ 42, /designs/draw/plays/ 42.
- **Studio embed:** the empty strip is gone; the court starts at the top of the stage on Passport (print), Tactics Board (chalk) and The Ticket (studio), with "Play" directly under it.
- **#contact** is headed "How to reach Richard"; the text under it still says a public route will be added once Richard chooses one.
- **Measured checks** on the five designs and /plays/, light and dark, 390 and 1366: axe 0, no overflow, no text under 16 px, Esc closes every menu with focus returned. Phone lengths 6,535 to 7,041 (/plays/ 3,226).

**Keeps 4, M4.** Left for the cl-8 keeper: fix 2, the photo towards most of the first screen on Passport, Scouting Report, The Draw and The Ticket; and a public contact route, which only Richard (through Dinis) can give.

**Studio 0b0603c (addendum):** the re-check's embed frames straddled the hub's deploy, so Passport and Tactics Board were re-shot at 390 with the hub on **0b0603c** (built 05:13:03): nothing above the court on either (the canvas at 0 px, "Play" under it at 191 and 205 px). The hub's own embeds keep their toolbar row (Scoreboard, Arcade: 48 px, court from 50 px; /learn/, studio theme: 40 px, court from 42 px). The row is dropped only where a site moves Play below the court.
