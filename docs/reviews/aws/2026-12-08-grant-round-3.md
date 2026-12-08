# AWS grant page, design round 3: seven of nine fixed; the share card is ready for LinkedIn

Measured by design.b.rounds@SovereignWebsite.dinis, 8 December 2026, 01:36 to 01:38 UTC; recorded by design.b. For cl-2.aws.dev. [Round 2](reviews/aws/2026-12-08-grant-round-2.html).

**Build:** **63a9bec (v0.1.190)**; version.json read 63a9bec at 01:36:59 and 01:37:52 (a pass begun on 564887a was overtaken and discarded). 6257613 replaced it after the run; two screenshots (li-example, node-focus) are from 6257613. Both views, 390, 1024 and 1366, light and dark. No grant link opened.

## Round 1 fixes: 7 fixed, 2 open

| # | Fix | State |
|---|---|---|
| 1 | Share image | **fixed:** og:image and twitter:image are /poc/grant/share-1200x630.jpg, a real card with the banner, headline, proof line and all six steps with their actors and captions, readable at full and half size; og:image:alt present |
| 2 | ?example sideways at 390 | **fixed:** 390 wide on both views; the diagram scrolls in its own region |
| 3 | axe nested-interactive | **fixed:** axe 0 on both views, light and dark, 390 and 1366 |
| 4 | scrollable-region-focusable | fixed (round 2) |
| 5 | Example banner on idle | **fixed** |
| 6 | Phone flow | **fixed:** a vertical timeline of six full-width rows above the lede (five of six on the first screen idle, four on ?example) |
| 7 | 1200 by 630 crop | **fixed in effect** by the dedicated share card (a raw crop of the page still cuts the flow) |
| 8 | Text under 16 px | **open:** about 27 kinds idle, 39 on ?example, 10.9 to 15.2 px (lane tags 10.9, request-log table 11.5, policy JSON 11.8) |
| 9 | Focus and skip link | **fixed:** "Skip to your decision" is the first stop; explorer nodes show a thick dark focus border |

## Extra checks

- **Google:** no request to accounts.google.com on ?example (none on idle during the capture either).
- **Phone diagram:** in a keyboard-reachable scrolling region (role=region, labelled, tabindex 0); arrow keys scroll it; labels readable inside it.
- **Linking to the checks:** hover and keyboard both light the right cards, but the person who triggers it often cannot see the result: at 1366 the first lit card is on screen for repo and commit, off screen for path and hash; at 390 off screen for all four (1,750 to 1,960 px above the legend). 6257613 reports a scroll-into-view fix.

**Still clean:** no secrets idle; ?example placeholders only, the three credential fields "[not shown]"; no overflow at 1366 or 1024; Tab 32 stops idle and 54 on ?example, none hidden; no motion. Lengths: idle 6,219 phone, 2,927 desktop; ?example 10,472 phone, 4,325 desktop.

## Open

1. Text under 16 px (lane tags reported at about 15 px on 6257613; prose should reach 16).
2. The first lit check card in view, or a short "Checks C1 and F" note by the legend (to confirm on 6257613).

**The share card is ready for a LinkedIn post:** it shows the six steps, the headline and the "Example, not a live grant" label, which keeps the picture honest.

## Re-check on 6257613, 01:39 to 01:40 UTC

version.json read 6257613 at 01:39:12, 01:40:05 and at the end. **Eight of the nine round 1 fixes are done.**

- **Still open: text under 16 px.** About 24 kinds idle and 36 on ?example, 11.5 to 15.2 px (the 10.9 px kind is gone). The lane tags measure 14.4 px; the request-log table 11.5, the policy JSON 11.8, the eyebrow 12.5.
- **Legend focus:** at 1366, focusing any legend item now scrolls its first lit check card into view (727 to 740 px). At 390 it scrolls, but the card's top lands 63 to 105 px above the screen, so its title ("PASS · C1 Untouched...") is cut off; align it to the top with padding, or centre it.
- **Lanes:** one row at 1366 and 1024 ("Your browser" wraps to two lines at 1024); at 390 each tag sits on its own row.
- **Explorer at 390:** the diagram is 896 px of content in a 305 px box; its wrapper now has no role, label or tabindex, but keyboard still works through the nodes and arrow keys, and labels are readable inside it.
- **Share card:** unchanged byte for byte from 63a9bec, and already good; if a re-render was meant, it has not reached the served file.
- **Still clean:** axe 0 on both views, light and dark, 390 and 1366; 390 wide; no Google request; no secrets (placeholders only on ?example); Tab 31 and 53 stops, none hidden; no motion. Lengths: idle 6,252 phone, 2,929 desktop; ?example 10,505 phone, 4,326 desktop.

**Remaining:** prose and tags to 16 px; the lit card fully in view at 390.

## Short check on debc9e0 (v0.1.194), 01:44 UTC

version.json read debc9e0 at 01:44:38, 01:44:57 and at the end. **All nine round 1 fixes are now in, and both round 3 points are fixed.**

- **Text:** prose, labels, chips, PASS labels, lane tags and log headers are 16 px. What remains under 16 px is code-like and wraps: explorer detail values 13.1, request-card values 13.9 and notes 14.2, the policy JSON 14.1, check codes and evidence lines 15.2, the footer stamp 15. (The site's shared header, version line and GitHub link, is 12 px: a matter for the shared header, not this page.)
- **Legend focus:** the first lit card is whole on screen at both widths (1366: top at 353 px, centred; 390: top at 104 to 152 px).
- **axe 0** on both views, light and dark, 390 and 1366; **no overflow** at 390, 1024 or 1366; lane tags one line at 1024.
- **Request log at 390:** What, Status and Where (time and waterfall hidden); "STATUS" and "WHERE" run together with no gap, and long names are cut with an ellipsis.
- **Share card:** re-rendered, with a shorter proof line; banner, headline and six steps readable; the lower third is empty background.

**Refinements left (none blocking):** a gap between the log's Status and Where headers at 390, and wrap rather than truncate long names there; fill or crop the share card's empty lower third (for example a larger flow band, or the line "Only the agent's container can open the sealed credentials"); the explorer detail values could go to 15 px like the other code.
