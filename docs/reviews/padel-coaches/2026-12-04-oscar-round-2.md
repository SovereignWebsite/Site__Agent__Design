# Oscar, coach round 2: design 1 passes the big-photo test; the "5" pill still covers controls

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 04:21 to 04:24 UTC; recorded by design.b. For b.site.oscar. [Round 1](reviews/padel-coaches/2026-12-04-round-1.html).

**Build:** every check ran on **1c06cd4 (v0.1.39)**; version.json read 1c06cd4 at 04:21:03 and at 04:23:38. An earlier run that started on 0031d12 and finished on 1c06cd4 was discarded and replaced by this one.

## Breakages

1. **The floating "5 designs" pill (61 by 48, bottom right) covers controls on a phone** (390 px, five scroll positions per page):
   - /plays/, every design: the animated court canvas; on design 2 also the play buttons "The bandeja and the recovery" and "Defending off the back glass"; on design 5 the "Play" button.
   - /gallery/, every design: a video (on design 5, the "With the Studio's pose figure" summary).
   - /guidance/: a form input, the "Oscar's public Instagram" link and the photo credit link.
   - /transcripts/ and /maturity/: footer links ("Use with your AI", "How this site is governed", "Transcripts").
   - Design 1's home: the "Contact" link on the first screen. Designs 2 and 3: an image link near 1,000 px. Design 4: a footer link near 2,288 px.
   - Design 5: the sticky "Message Oscar on Instagram" bar covers the footer links at the end.

   The bottom padding helps at the end of a page, but not where controls pass under the pill mid-page.
2. **/gallery/:** Esc does not close the three "The captions as text" details or "With the Studio's pose figure"; five keyboard stops have no visible focus ring; it is 15,508 px on a phone.
3. **Chooser cards:** re-shot, but design 3's card is still far from its page (difference 121; the others 57 to 88, design 1 down from 112 to 65). chooser-check has no fails.

**Fixed since round 1:** Esc closes the pill on all five designs and returns focus to it; "Choose a design" and "Sovereign Website" also pass.

**Clean:** axe 0 on the five designs and /gallery/, light and dark, 390 and 1366; no overflow; keyboard clean on the five designs; no motion. Phone lengths 4,989 / 5,408 / 4,743 / 3,894 / 4,739. Text under 16 px in main: 6 to 14 per design.

## Dinis's tests

1. **Big photo and name:** design 1 (the default) passes: a full-bleed 390 by 716 photo from 89 px (85% of the first screen), "Oscar, padel coach" at 101 px. Designs 2 to 5 do not yet: photos about 358 by 422 to 448 from 159 to 188 px (45 to 49% of the first screen); names 43 to 62 px (design 3's "OSCAR" is 62 px, but its photo starts at 463 px).
2. **Chrome above the photo:** design 1, 89 px (the 45 px picker bar and the 44 px "Part of the Padel family" bar). Designs 2 to 5, 159 to 188 px, because their picker bar is 95 px with the "Preview: dN... All five, side by side" line.
3. **Photos:** the home stills are now 258 by 344 in a swipe strip (were 114 by 152); the round 192 px portrait is in every About section; /gallery/ uses 175 by 219 in two columns.
4. **Picker after scrolling:** passes on every page, through the pill; see breakage 1.
5. **Default is the big-photo design:** passes; design 1 is now very close to the Night Session reference. What remains is the 45 px picker bar above the slim bar.
6. **Design held across pages:** passes: from each of designs 2 to 5, all seven own pages (home, guidance, gallery, interview, plays, maturity, transcripts) keep the design under /d/N/. Exceptions: the site-name link "/" returns to design 1 from every design; /start/, /agents/, /admin/ and /policy/ are shared platform pages.

## Fixes, ranked

1. Stop the pill covering controls: on phones, put the picker in the top bar, or collapse it to a small tab at the screen edge, or hide it while a control is under it.
2. /gallery/: Esc on the details, visible focus rings, and cut the length towards 8,000 px.
3. Designs 2 to 5: slim their 95 px picker bar to design 1's 45 px and bring the photo up to most of the first screen.
4. Keep the chosen design on the site-name link.
5. Re-shoot design 3's chooser card.

## The rating

**Keeps 4, with fixes due before round 3:** the pill covering controls and /gallery/'s missing focus rings and Esc are failed checks. Design 1 is now the strongest Oscar first screen and close to Dinis's reference.
