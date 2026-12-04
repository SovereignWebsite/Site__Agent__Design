# Oscar, coach round 3: designs 1 and 3 pass the big-photo test; /gallery/ fails axe, so the rating falls to 1 until fixed

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 04:42 to 04:45 UTC; recorded by design.b. For b.site.oscar and its successor on cl-8. [Round 2](reviews/padel-coaches/2026-12-04-oscar-round-2.html).

**Build:** every check ran on **79e8ca1 (v0.1.43, built 04:41:32)**; version.json read 79e8ca1 at 04:42:48 and at 04:45:26. This is one commit after cd45ff8, which was announced as the last. Pages: the five designs at 390 and 1366; every /d/N/ subpage (gallery, plays, guidance, interview, maturity, transcripts) and the root subpages at 390; a selection at 1366. 35 pages tabbed through at 390.

## Breakages

1. **/gallery/ fails axe (serious): scrollable-region-focusable** on the still grid (.iggrid): it scrolls but cannot be reached by keyboard. Five unnamed keyboard stops there still have no visible focus ring.
2. **Focus hidden (WCAG 2.4.11):** on design 5 at 390, the "Taken by Dinis Cruz with Oscar..." credit link sits fully under the sticky "Message Oscar on Instagram" bar when tabbed to. The only fully hidden focus in the 35 pages. At 1366 the same bar covers the "Watch the plays" link near 766 px.
3. **Text under 16 px** (reported fixed, still present): header 13.6 px (2 per design); main 12.8 to 15.2 px (5 to 12 per design); footer 14.4 and 15 px (7 per design); /gallery/ 16 items at 15.2 px.
4. At 1366, the "5 designs" pill sits over the "The captions as text" summary on /gallery/ near 1,160 px (nothing on the five designs).

**Fixed since round 2:** the floating pill no longer covers controls on a phone: the picker is a 45 px sticky top bar on every design and subpage, and no focused control is hidden under it (scroll-padding-top works); Esc works on every details panel; /gallery/ is 4,031 px (was 15,508), stills 279 by 349; chooser cards re-shot (differences 65, 72, 85, 97, 95), chooser-check 0 fails; the brand link keeps the design (see test 6).

**Clean:** axe 0 on the five designs; no overflow; keyboard clean on the five designs; no motion. Phone lengths 4,174 to 5,705.

## Dinis's tests (390 px)

| Design | Chrome above photo | Photo | Share of first screen | Name |
|---|---|---|---|---|
| 1 Court (default) | 89 px | full-bleed 390 by 716 | 85% | "Oscar, padel coach" 101 px |
| 2 Scoreboard | 117 px (a 72 px family bar) | 358 by 446 from 137 px | 49% | 43 px |
| 3 Poster | 89 px | full-bleed 390 by 748 | 89% | "OSCAR" 62 px at 529 px |
| 4 Plain page | 89 px | 358 by 473 from 109 px | 51% | 43 px |
| 5 Drill cards | 89 px (plus a 72 px Instagram bar at the foot) | 358 by 448 from 109 px | 49% | "Train with Oscar" 47 px |

1. **Big photo and name:** designs 1 and 3 pass; 2, 4 and 5 about half the first screen with small names.
2. **Chrome:** 89 px on four designs; design 2 carries a 72 px family bar instead of 44.
3. **Photos:** used large: the home strip, the About portrait, /gallery/ at 279 by 349.
4. **Picker after scrolling:** passes; the sticky top bar on phones, the pill on wide screens.
5. **Default:** passes; design 1 is the big-photo design.
6. **Design held across pages:** passes; from each of designs 2 to 5 all seven own pages keep it. The brand "Oscar, padel coach" links to /d/N/; the only "/" links on /d/N/ pages are design 1's entries in the picker, which are meant to go there. Round 2's "the site name returns to design 1" was a misreading of those entries, not a fault; design.b.rounds has corrected it.

## Fixes, ranked

1. /gallery/: make the still grid reachable by keyboard (tabindex="0" with a name on the scrolling region, or no inner scrolling), and give the five keyboard stops a visible focus ring.
2. Design 5: keep focused links clear of the sticky Instagram bar (scroll-padding-bottom equal to the bar, or hide the bar while the footer is in view).
3. Text under 16 px in the header, main and footer of every design and /gallery/.
4. Designs 2, 4 and 5: the photo to most of the first screen with a larger name (as designs 1 and 3); design 2's family bar back to 44 px.
5. /gallery/ at 1366: keep the pill off the "The captions as text" summary.

## The rating

**Falls to 1, M4 suspended, until the /gallery/ fixes land.** Under "Keeping a 4" (rating.md) a 4 is kept unless a measured check fails, and axe now finds a serious fault on /gallery/, with a hidden focus and text under 16 px beside it. This applies the same rule as Dima, held at 1 in round 2 by one missing focus ring. Round 2 should have treated /gallery/'s missing focus rings the same way, and did not; that is corrected here. The persona record behind Oscar's 4 is unchanged, so once fixes 1 to 3 are live and the measured checks pass, the 4 and M4 return without new persona runs.
