# Oscar, coach round 5: keeps 4; Poster is the closest to 5, held back by a shared opening and missing facts

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 10:50 to about 10:56 UTC; recorded by design.b. One more round on account B, asked for by Dinis through b.padel.studio. For b.site.oscar. [Round 4](reviews/padel-coaches/2026-12-04-oscar-round-4.html).

**Build:** every check, capture and persona view on **79d7f83 (v0.1.50, built 05:46:33)**; version.json read 79d7f83 at 10:50:30, at 10:53:21 and at the end of the persona run. It is newer than 256ecd9, the last build re-checked.

## Breakages

1. **Design 5: the sticky "Message Oscar on Instagram" bar covers the hero text.** At 1366 the bar (828 to 900 px) covers the lower part of "Train with Oscar" (752 to 891 px), half hiding "Oscar"; at 390 it (772 to 844 px) covers the end of the intro line (672 to 789 px). Two personas flagged it. No focusable control is hidden, so this is a visual overlap, not a focus fault.

**Clean:** axe 0 on the five designs and /gallery/, light and dark, 390 and 1366; no overflow; no text under 16 px; Esc closes every menu with focus returned; no motion; every focus stop shows a ring (35 to 41 per design; /gallery/ 65, the browser's native video controls as before); no focus hidden on 21 pages at 390 or on the designs, /gallery/ and /plays/ at 1366; at 1366 the margin "5" covers nothing. chooser-check 0 fails; card-to-page differences 66, 91, 85, 106, 100, so designs 4 and 5's cards likely predate their latest first screens. Phone lengths 4,238 to 5,762 (/gallery/ 4,117).

## Dinis's tests (390 px)

Chrome is 93 px on every design (the 45 px sticky picker bar and the 48 px family bar).

| Design | Photo | From | Share of first screen | Name |
|---|---|---|---|---|
| 1 Court (default) | 390 by 716 | 93 px | 85% | 101 px |
| 2 Scoreboard | 390 by 490 | 113 px | 58% | "Oscar" 86 px |
| 3 Poster | 390 by 748 | 93 px | 89% | 62 px |
| 4 Plain page | 390 by 540 | 113 px | 64% | over the photo at 464 px |
| 5 Drill cards | 390 by 540 | 113 px | 64% | "Train with Oscar" 47 px |

Photos used large (home strip 258 by 344, /gallery/ 279 by 349); the picker always visible (sticky bar on phones, margin "5" at 1366); design 1 is the default big-photo design; test 6 passes (all seven pages keep the design from each of designs 2 to 5).

## Personas (five, as in coach round 1; one run)

Every design has a working Instagram contact, so a yes is a real yes.

| Design | Yes | Look | Exciting | Look 4 or more | Would show a friend |
|---|---|---|---|---|---|
| 1 Court | 3/5 | 3.6 | 2.6 | 3 | 3/5 |
| 2 Scoreboard | 2/5 | 3.0 | 3.0 | 1 | 1/5 |
| 3 Poster | 3/5 | 3.8 | 3.4 | 4 | 4/5 |
| 4 Plain page | 1/5 | 2.8 | 1.4 | 1 | 1/5 |
| 5 Drill cards | 2/5 | 3.2 | 3.2 | 2 | 3/5 |

The one design each would show a friend: the beginner Scoreboard ("the scoring explainer"); the club player, the parent ("the most trustworthy look") and the sceptic ("if any") Poster; the low-vision reader Plain page.

**Why not (14 noes):** 10 are content: the sceptic on all five, for no proof (no reviews, results or qualifications; the only video is "Richard coaching Oscar on volleys"), and the parent on all five ("He has not said yet which ages and levels he coaches"; no venue, price or session). 4 are design: Plain page has no action pictures on the page, only "See also" links (beginner, club player); Scoreboard's bold monospace is tiring (low vision); Drill cards' sticky bar covers text and its cards swipe sideways (low vision).

**Told apart:** yes below the first screen (court grid, scoreboard, gig-poster bill, document, drill cards). On a phone, designs 1 and 3 open alike (the same blue-hoodie photo, a dark overlay, a huge name, a pill button), and design 4 uses the same photo. On desktop, Poster's hero enlarges his face until it blurs, with his eyes closed. (The personas thought the switcher vanished halfway down; that is the full-page capture: live, the 45 px bar stays pinned.)

## Towards 5

Level 5 (rating.md): a distinctive look that is clearly the owner's, fast (under 100 KB before images), and synthetic users rating the look 4 of 5 or better.

- **Speed: passes with room to spare.** Each design's home is 16.4 to 18.6 KB without images (HTML, CSS and JS, headers included; no web fonts; base.css 5.9 KB the largest file). Images are 114 to 224 KB a page.
- **Poster (design 3) is the closest:** look 3.8, four of five at 4, four would show a friend. Held back by opening like Court on a phone (not yet distinctive), by the blurry desktop crop, and by the sceptic and the parent, both for content.
- **Court (design 1):** look 3.6; exciting only 2.6, flat text panels for the offers, and the same opening as Poster.
- **Drill cards (design 5):** 3.2, held back by the sticky-bar overlap and the sideways swipe.
- **Scoreboard and Plain page:** further off (3.0 and 2.8): the monospace hurts low vision; Plain page has no pictures inline.
- **The content ceiling:** proof, ages and levels, venue and price cap the sceptic and the parent at about 3 on every design. Design alone is unlikely to bring any design to five of five at 4 until Oscar gives those facts, through Dinis.

## Fixes, ranked

1. Design 5: keep the sticky Instagram bar off the hero text (start it after the hero, or give the hero bottom padding equal to the bar).
2. Poster: its own opening photo, not Court's, and a desktop crop that keeps his face sharp with his eyes open.
3. Court: lift the offers out of flat text panels (pictures, the court motif), to raise exciting from 2.6.
4. Plain page: action pictures inline, not only "See also" links; Scoreboard: a less heavy face for long text.
5. Drill cards: a stacked layout on phones instead of the sideways swipe.
6. Re-shoot the chooser cards for designs 4 and 5.
7. Content, for Oscar through Dinis: ages and levels coached, venue, price or session format, and any proof (results, qualifications, a short review). Not to be written without him.

## The rating

**Keeps 4, M4.** Every measured check passes; Court, the design that earned the 4, is at look 3.6, above the 3.4 line. Poster has four of five at look 4 in this run, a first run towards making it a second 4-level design. Level 5 is not reached: speed passes, but no design has the look of all five personas at 4, and the openings are not yet distinct. M5 is Oscar's yes.
