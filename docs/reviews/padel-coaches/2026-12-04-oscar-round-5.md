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

## Re-check and second persona run on 273ae39, 11:15 to 11:20 UTC

version.json read 273ae39 at 11:15:23, at 11:18:02 and after the persona run (a first try that began on 3a8e9d4 was overtaken mid-run and discarded). **Nothing measured has changed since 79d7f83:** first-screen boxes match to the pixel, page weights to 0.1 KB, chooser differences are again 66, 91, 85, 106, 100, and design 5's overlap is unchanged; the round 5 fixes are not live yet (the keeper moved to cl-8.padel.oscar, which this account cannot reach; the list is relayed through Site__Sport__Padel docs/studio/relay/, ce9ef9d).

**Still open:** design 5's sticky Instagram bar over the hero text (1366: bar 828 to 900 px over "Train with Oscar" at 752 to 891 px; 390: bar 772 to 844 px over the intro line at 672 to 789 px). No other design has a fixed bar over its hero. **New, checked:** design 5 is the only design with no "Who is it for?" block (designs 1 to 4 have it); the parent named it.

**Measured set:** all pass, as in round 5 (axe 0 in every view; no overflow; no text under 16 px; Esc; no motion; rings on every stop; no hidden focus on 9 pages at 390 and 6 at 1366; test 6 seven of seven; weight 16.4 to 18.6 KB).

**Second persona run** (same prompt, on the 273ae39 captures):

| Design | Yes | Look | Exciting | Look 4 or more | Would show a friend |
|---|---|---|---|---|---|
| 1 Court | 3/5 | 4.0 | 3.0 | 5 | 3/5 |
| 2 Scoreboard | 2/5 | 3.2 | 3.4 | 2 | 2/5 |
| 3 Poster | 3/5 | 4.2 | 4.0 | 5 | 4/5 |
| 4 Plain page | 1/5 | 3.2 | 1.2 | 1 | 1/5 |
| 5 Drill cards | 2/5 | 3.2 | 3.4 | 2 | 2/5 |

Looks per persona (beginner, club player, parent, low vision, sceptic): Court 4, 4, 4, 4, 4; Poster 4, 5, 4, 4, 4; Drill cards 4, 4, 3, 2, 3. The one each would show a friend: beginner Scoreboard; club player Poster; parent Court; low vision Court; sceptic Poster ("if any"). Why not: 14 noes, 10 content (the sceptic on all five for no proof; the parent on all five for ages and levels), 4 design (Plain page's photos only as links; Scoreboard's monospace; Drill cards' bar cutting the intro mid-word and the carousel hiding cards).

**Two-run reading:** **Poster reaches 4** (four of five at look 4 or more in round 5, five of five now; mean 3.8 then 4.2), a second 4-level design beside Court. Court has five of five once (three in round 5), so one more run decides it. **Level 5 is still not reached:** Poster's look (4.2) and weight (17.6 KB) meet the bar, but "distinctive" does not: both runs said Court's and Poster's phone first screens look alike (the same photo, dark overlay, big name and one button). The blurry, eyes-closed desktop crop and the content gap also remain.

**The rating: keeps 4, M4,** now with Poster at 4 as well as Court. The round 5 fixes, design 5's "Who is it for?" block, and Poster's own opening are what stand between the site and 5, with Oscar's facts through Dinis.

## Re-check and third persona run on c79dce4, 11:25 to 11:30 UTC

version.json read c79dce4 at 11:25:15 and at 11:27:55 (a first pass that began on 25d253d, live at 11:22:25, was overtaken mid-run and discarded). The round 5 fixes have begun to land.

**Changed since 273ae39:**
1. **Poster's first screen is its own:** a different photo (the serve toss, 390 by 748 from 93 px, 89%), with "OSCAR / PADEL COACH" moved to the top (103 px). Plain page still uses Court's beanie photo.
2. **Design 5's hero text is clear of the sticky bar** at both widths.
3. Poster's chooser card re-shot (difference 69); designs 4 and 5 still 106 and 99.
4. Phone lengths: Court 5,954; Scoreboard 5,465; Plain page 4,551; Drill cards 5,359.

**Breakage, in a new form:** design 5's sticky Instagram bar now covers other first-screen content: at 390 (bar 772 to 844 px) the nav links "Offers", "Photos and video", "Plays" and "Contact" (784 to 810 px) and the start of the "Draft. Oscar has not seen this site yet" note; at 1366 (bar 828 to 900 px) the draft note (797 to 834 px). No focus is hidden (tabbed links scroll clear), but on load those four links cannot be seen or tapped until the page is scrolled. Design 5 still has no "Who is it for?" block.

**Measured set:** all pass (axe 0 in every view; no overflow; no text under 16 px; Esc; no motion; rings on every stop; no hidden focus on 9 pages at 390 and 6 at 1366; test 6 seven of seven; chooser-check 0 fails; weight 16.7 to 18.8 KB). First screens at 390 unchanged in share (85, 58, 89, 64, 64%); chrome 93 px.

**Third persona run:**

| Design | Yes | Look | Exciting | Look 4 or more | Would show a friend |
|---|---|---|---|---|---|
| 1 Court | 3/5 | 4.0 | 3.4 | 5 (4, 4, 4, 4, 4) | 3/5 |
| 2 Scoreboard | 2/5 | 2.8 | 2.4 | 0 | 1/5 |
| 3 Poster | 3/5 | 3.8 | 3.4 | 4 (4, 4, 4, 4, 3) | 3/5 |
| 4 Plain page | 2/5 | 3.0 | 2.0 | 1 | 1/5 |
| 5 Drill cards | 3/5 | 3.4 | 3.2 | 2 | 1/5 |

The one each would show a friend: beginner Drill cards; club player Court; parent Plain page ("the caveats are on the first screen"); low vision Poster ("the biggest type"); sceptic Court ("the most visible evidence"). Why not: 12 noes, 10 content (the sceptic on all five for proof, the parent on all five for ages and levels), 2 design (Scoreboard's monospace; Plain page's photos under "See also"). Drill cards rose from two yeses to three. Persona notes, not measured: Court's hero photo looks soft; Poster has red link text on white.

**Three-run reading:** **Court holds 4 on the persona record** (five of five at look 4 or more in the last two runs). **Poster holds 4** (four, five, then four of five). **Level 5 is still not reached:** both now meet the look bar and the weight bar, but on a phone the personas still see Court, Poster and Plain page opening alike (a full-bleed dark photo, a big name, one button); Poster's own photo has not yet made its layout distinct. The content gap (proof; ages and levels) still causes 10 of the 12 noes.

## Fixes for the next round (to cl-8.padel.oscar, by relay)

1. Design 5: keep the sticky Instagram bar off the first screen's nav links and draft note (start the bar after the first screen, or reserve its height at the foot of the first screen).
2. Design 5: add the "Who is it for?" block the other four have.
3. Make the first screens distinct in layout, not only photo: Poster as a poster (type-led composition, the photo inset or cut out), Plain page on its own photo with a document layout, leaving Court as the full-bleed dark hero.
4. Re-shoot the chooser cards for designs 4 and 5.
5. Check Court's hero photo sharpness and Poster's red link contrast on white (persona notes).
6. Content, for Oscar through Dinis: proof, and the ages and levels he coaches.

**The rating: keeps 4, M4,** with Court and Poster both at 4 on two runs or more.

## Re-check on 466526e, 11:34 to 11:37 UTC (no persona run)

version.json read 466526e at 11:34:08 and at 11:36:46 (a pass begun on 60090de, live at 11:31:12, was overtaken and discarded). The phone first screens are unchanged against c79dce4 (pixel difference 0.0 on designs 1 to 4, 2.3 on design 5), so no persona run.

- **Still open:** design 5's sticky bar over its first-screen nav links ("Offers", "Photos and video", "Plays", "Contact") and the draft note at 390, and over the draft note at 1366; design 5 still has no "Who is it for?" block. No focus is hidden.
- **Layout distinctness, measured:** Poster is now its own (the serve-toss photo, the name at the top, a white button). Court and Plain page still share the beanie portrait with the name in the lower half and one button below; Plain page differs mainly by its serif type, a framed rather than full-bleed photo and a black button. Of the three, Court and Plain page are the pair a phone user may still read as alike.
- **Measured set:** all pass (axe 0 in every view; no overflow; no text under 16 px; Esc; no motion; rings; no hidden focus on 8 pages at 390 and 6 at 1366; test 6 seven of seven; chooser-check 0 fails, cards 66, 91, 69, 106, 99; weight 16.7 to 18.9 KB; phone lengths 4,551 to 5,739).

**Keeps 4, M4.** Next: design 5's bar and "Who is it for?"; Plain page on its own photo and layout; re-shoot cards 4 and 5.
