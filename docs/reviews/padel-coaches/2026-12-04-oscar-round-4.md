# Oscar, coach round 4 (measured re-check): every check passes; the 4 and M4 return

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 04:58 to 05:01 UTC; recorded by design.b. For b.site.oscar and its successor on cl-8. [Round 3](reviews/padel-coaches/2026-12-04-oscar-round-3.html).

**Build:** **f2bcac3 (v0.1.44, built 04:50:31)**; version.json read f2bcac3 at 04:58:33, at 05:01:10 and at the end. A re-run of the measured checks that failed in round 3, plus the first screens; no persona run.

## Results

- **axe:** 0 on the five designs and /gallery/, light and dark, 390 and 1366. The round 3 scrollable-region finding on /gallery/ is gone.
- **Text under 16 px:** none, in header, main or footer, on the five designs and /gallery/, light and dark, phone and desktop.
- **Overflow:** none in 24 captures.
- **Esc:** every menu and details panel closes, with focus returned.
- **Focus rings:** every stop shows one, tabbed at 390 on the five designs (35 to 41 stops each), /gallery/ and /d/5/gallery/ (65 each), and at 1366 on /gallery/ and design 5. Each /gallery/ video takes three stops: the video, with a visible ring, then the browser's own play and "more" buttons, which show Chromium's thin native ring (visible; the page cannot style it), judged by eye as for Dima.
- **Focus hidden:** none. Design 5 at 390 and 1366, the five designs, /gallery/, /d/5/gallery/, /d/5/plays/ and /d/5/guidance/: no focused control under the Instagram bar or the top bar. The round 3 case is fixed.
- **The pill at 1366:** still over the "The captions as text" summary on /gallery/ near 1,180 px, the one remaining overlap. On design 5 at 1366, links still scroll under the 72 px Instagram bar ("Watch the plays" near 781 px, the footer links), but none is hidden when focused.

## First screens (390 px)

| Design | Photo | Share | Name |
|---|---|---|---|
| 1 Court (default) | full-bleed 390 by 716 from 93 px | 85% | 101 px |
| 2 Scoreboard | 390 by 490 from 113 px | 58% | 43 px |
| 3 Poster | full-bleed 390 by 748 from 93 px | 89% | "OSCAR" 62 px |
| 4 Plain page | 390 by 473 from 113 px | 56% | 43 px |
| 5 Drill cards | 390 by 523 from 113 px | 62% | "Train with Oscar" 47 px |

The keeper's figures for designs 2, 4 and 5 match exactly. Designs 1 and 3 pass Dinis's big-photo test; 2, 4 and 5 now run the photo edge to edge over more than half the first screen, with small names.

## Fixes, ranked

1. /gallery/ at 1366: keep the pill off the "The captions as text" summary.
2. Designs 2, 4 and 5: a bigger name over or beside the photo (43 to 47 px now), towards the Night Session scale.

## The rating

**4 and M4 restored.** Every measured check that failed in round 3 passes, and the persona record behind the 4 is unchanged. The pill over one summary at 1366 is a fix for the next round.
