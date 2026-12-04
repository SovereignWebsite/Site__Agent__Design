# Oscar, coach round 2: design 1 passes the big-photo test; the "5" pill still covers controls

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, about 04:15 to 04:20 UTC; recorded by design.b. For b.site.oscar. [Round 1](reviews/padel-coaches/2026-12-04-round-1.html).

**Builds:** the measured checks, motion, chooser-check and the first-screen tests ran on **0031d12 (v0.1.38)** (version.json at 04:15 and 04:18). Test 6 and the overlap re-runs finished on **1c06cd4 (v0.1.39)** and matched 0031d12 wherever both ran. 1c06cd4 also changed the first screens of designs 2 to 5 (a slimmer bar, bigger photos and names), which this round did not measure; round 3 does.

## Breakages

1. **The floating "5" pill covers controls on a phone** (390 px, five scroll positions): the court canvas on /plays/ (all designs); a video on /gallery/; a form input and the Instagram link on /guidance/; a link on /transcripts/; the "Contact" link on design 1's first screen; image links near 1,000 px on designs 2 and 3; a footer link on design 4; and on design 5 the sticky Instagram bar covers the footer links at the end. It no longer covers the Instagram button on design 1.
2. **/gallery/:** Esc does not close the "The captions as text" details (three) or "With the Studio's pose fi..."; five keyboard stops have no visible focus ring; it is 15,498 px on a phone.
3. **Chooser cards:** designs 1 and 3 still differ from their pages (112 and 117, the others 40 to 54); design 1's card does not show the new full-bleed hero. chooser-check itself has no fails.

**Fixed since round 1:** Esc closes the pill on all five designs and returns focus to it.

**Clean:** axe 0 on the five designs and /gallery/, light and dark, 390 and 1366; no overflow; keyboard clean on the five designs; no motion on the designs. Phone lengths 4,838 / 5,094 / 4,784 / 3,850 / 4,717. Text under 16 px in main: 6 to 14 per design (32 on /gallery/).

## Dinis's tests

1. **Big photo and name:** design 1 (the default) passes: a full-bleed 390 by 716 photo from 176 px (79% of the first screen) with "Oscar, padel coach" at 101 px. Designs 2 to 5 were measured on 0031d12 (photos 338 to 473 px tall from 246 to 550 px, names 26 to 62 px), before 1c06cd4 enlarged them.
2. **Chrome above the photo:** design 1, 176 px (a 45 px picker bar and a 131 px header); designs 2 to 5, 246 to 272 px on 0031d12.
3. **Photos:** the round Instagram portrait is in every About section; the home strip stills were still 114 by 152 on 0031d12 (1c06cd4 reports a swipe strip of large stills); /gallery/ uses them at 175 by 219.
4. **Picker after scrolling:** passes on every page (the 61 by 48 pill); see breakage 1.
5. **Default is the big-photo design:** passes; the remaining gap to the Night Session reference is the header between the picker bar and the photo.
6. **Design held across pages:** passes, 7 of 7 nav links from each of designs 2 to 5. Exception: the site name links to "/", which returns to design 1. /start/, /agents/, /admin/ and /policy/ are shared platform pages.

## The rating

**Keeps 4, with fixes due before round 3:** the pill covering controls and /gallery/'s missing focus rings and Esc are failed checks. Design 1 is now the strongest Oscar first screen and close to Dinis's reference.
