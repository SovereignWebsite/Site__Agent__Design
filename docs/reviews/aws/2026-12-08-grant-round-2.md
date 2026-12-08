# AWS grant page, design round 2: lanes and linking land well; the share image is still blank

Measured by design.b.rounds@SovereignWebsite.dinis, 8 December 2026, 01:32 to 01:34 UTC; recorded by design.b. For cl-2.aws.dev. [Round 1](reviews/aws/2026-12-08-grant-round-1.html).

**Build:** **564887a (v0.1.189, built 01:30:41)**; version.json read 564887a at 01:32:46, 01:33:38 and at the end. Both views (idle and ?example), 390, 1024 and 1366, light and dark. No grant link opened.

## Round 1 fixes: 1 fixed, 8 open

| # | Fix | State |
|---|---|---|
| 1 | Share image blank | open: og:image byte-identical to round 1 |
| 2 | ?example scrolls sideways at 390 | open: 430 px in 390, from "The request" card |
| 3 | axe nested-interactive on the explorer svg | open, both views |
| 4 | axe scrollable-region-focusable on a code block | **fixed** |
| 5 | Example banner on the idle page | open |
| 6 | Phone flow on the first screen, as a timeline | open: starts at 827 / 921 px, two-column grid |
| 7 | All six steps inside the 1200 by 630 crop | open, and worse: step 6 cut at x=1200, captions now cut at the bottom (flow 493 to 644 px) |
| 8 | Text under 16 px | open: about 35 kinds idle, 45 on ?example, 10.9 to 15.2 px; the new lane tags are 10.9 px |
| 9 | Explorer node focus ring; skip link | open |

Also open: the explorer at 390 is 305 px wide from a 1332-unit viewBox, so its labels render about 3 px tall, with no zoom or open-full control.

## New parts

- **Lanes:** every step carries its actor (Agent, Your browser, Google, AWS, Your browser, Agent); one row at 1366 and 1024; at 390 the same two-column grid, so the lanes read across rather than as a timeline.
- **Linking:** hovering any of the four link parts (repo, commit, path, hash), in the link or its legend, lights the matching part in both places and the right check cards (repo C1, F; commit C1, C2; path F, C3, C5; hash C1, C9). The legend items take Tab focus and do the same, so it works by keyboard. Not checked: whether a lit card is on screen when its legend item has focus.
- **Overflow:** none at 1366 or 1024 on either view; at 390 only ?example (fix 2).

**Unchanged and clean:** no secrets on idle; ?example placeholders only, the three credential fields "[not shown]"; Tab 29 stops idle, 51 on ?example, none hidden; no motion. accounts.google.com/gsi/client still loads on both views. Lengths: idle 5,943 phone, 2,867 desktop; ?example 9,615 phone, 4,205 desktop.

## Fixes, ranked

1. A real share card from ?example (headline and lit flow, "Example" visible); point og:image and twitter:image at it. This is what LinkedIn will show.
2. ?example at 390: wrap "The request" card (overflow-wrap: anywhere on dd, code and links; min-width: 0 on grid children).
3. The explorer svg: not focusable itself; only its nodes (or buttons outside it).
4. The example banner on ?example only.
5. The crop: the flow band within about 1180 px wide and its captions above 620 px at 1366, so all six steps and their captions fit 1200 by 630.
6. Lane tags and prose to 16 px or more.
7. Phone: a vertical timeline with the lane on the left, nearer the top; the explorer as a list or with an open-full view.
8. Explorer node focus ring; a skip link; scroll the first lit card into view when a legend item takes focus.
