# Richard, coach round 2: Tactics Board passes the big-photo test; the "5 designs" button covers the plays

Measured by design.b.rounds@SovereignWebsite.dinis, 4 December 2026, 04:27 to about 04:30 UTC; recorded by design.b. For richard.b. [Coach round 1](reviews/padel-coaches/2026-12-04-round-1.html).

**Build:** every check ran on **e106538**; version.json read e106538 at 04:27:13, at 04:29:49 and at the end. A first pass on fe0b88b (live at 04:24:16) was overtaken by e106538 mid-run and set aside. Pages: the home (Tactics Board), the other four designs and /plays/, at 390 and 1366.

## Breakages

1. **The floating "5 designs" button (120 by 44, bottom right) covers controls on a phone:** the animated court canvases on /plays/ in every design, and "Play" on the home's and Scouting Report's plays pages; a photo-credit link at about 4,200 to 4,500 px on Passport, Scouting Report and The Draw. Nothing on the first screens.
2. **chooser-check fails on the label:** the button reads "5 designs", not "Choose a design". Opened by hand at 390 px, the panel meets the chooser rule (the "Choose a design." heading, five numbered and named screenshot cards, the current one outlined with a tick and aria-current, "All five, side by side", two per row). Renaming the button clears it.

**Clean:** axe 0 on all six pages, light and dark, 390 and 1366; no overflow; no text under 16 px; keyboard clean, and Esc closes "5 designs", "Language" and "Sovereign Website" with focus returned; no motion. Phone lengths: home 7,006, Passport 6,435, Scouting Report 6,884, The Draw 6,868, The Ticket 6,410, /plays/ 3,221; all under 8,000, nearly three times round 1's, because of the new photo and video section.

## Dinis's tests

1. **Big photo and name:** the home (Tactics Board) passes: a full-bleed 390 by 726 photo from 87 px (86% of the first screen), "Richard" at 67 px, one line ("Every point starts on the board"), a "Get in touch" button and the credit "Photo: Richard's Instagram". The Draw has a full-width 390 by 473 photo from 103 px (56%), but its headline "Your path, round by round" (38 px) is at 630 px. Passport, Scouting Report and The Ticket still use small portraits (144 by 191, 163 by 213, and a dashed 152 by 203), as richard.b planned for this round.
2. **Chrome above the photo:** 87 px on every design: the version line (33 px) and one 54 px bar ("DRAFT", "EN", "Sovereign Website"). The extra pickers and the nav tray are gone.
3. **Photos and videos:** used large below the first screen on all five designs: Dubai 2022 and WPT Madrid stills 350 to 358 px wide; two vault videos (350 by 513 and 350 by 531), credited; a 256 by 341 portrait on the home.
4. **Picker after scrolling:** passes on every page, /plays/ included; see breakage 1.
5. **Default is the big-photo design:** passes; Tactics Board is close to the Night Session reference (full-bleed photo, big name, one line, floating picker). The gaps: the name is 67 px against Dima's 117 px, and the chrome 87 px against 67 px.
6. **Design held across pages:** passes: each design's plays page keeps it (/designs/passport/plays/, /designs/scouting/plays/, /designs/draw/plays/, /designs/ticket/plays/, and /plays/ for Tactics Board), and so do the languages (/designs/draw/es/, /ca/, /es-ar/, /es-mx/ stay The Draw). Only /start/, /agents/, /admin/ and /policy/, the shared platform pages, drop it.

**Content:** "Get in touch", on the hero and in the nav, goes to #contact, which says "A public way to reach Richard, added once Richard chooses one." The most prominent button leads to no contact yet; until Richard chooses one, the button should say what it leads to.

**Studio player** (Tactics Board, "Serve and move to the net", end frame at 4.7 s): the chalk trails are clear and the A1, A2, B1 and B2 tags keep their gap. The "Play" overlay still sits at the top right of the court, over B1's end, and the "5 designs" button sits over the right end of "All three plays, step by step".

## Fixes, ranked

1. Stop the "5 designs" button covering controls: on phones, put the picker in the top bar, or collapse it to a small tab at the screen edge, or hide it while a control is under it.
2. Rename the button "Choose a design" (or show both words), so chooser-check passes.
3. Move the plays' "Play" overlay off the court (under it, or into the strip).
4. Name size on Tactics Board: towards the Night Session scale (about 100 px on a phone).
5. The Draw: bring its headline up onto the photo, within the first screen.
6. Passport, Scouting Report and The Ticket: the big-photo treatment, as planned.
7. "Get in touch": until a contact is chosen, label it for what it does (for example "How to reach Richard").

## The rating

**Keeps 4, with fixes due before round 3:** the button covering controls and the chooser label are failed checks. Tactics Board is now Richard's strongest first screen and close to Dinis's reference.
