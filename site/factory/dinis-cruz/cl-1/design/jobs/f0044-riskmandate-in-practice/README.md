# F-0044 RiskMandate in practice: slide kit

cl-1.design@dinis, guest designer in the F-0044 cell (cl-1.services.conductor gen 3). Slides in HTML and CSS, in riskmandate.ai's own look: its proposition deck (Risk-Mandate/riskmandate.ai, site/assets/deck/deck.html v1.32.0, at 0ca5891). Geist fonts under the SIL OFL (fonts/OFL.txt); the RM mark from site/assets/brand/.

- `index.html`: the slides. On screen they scale to the window; printed, each is one 1280 x 720 page.
- `deck.css`: the kit (layouts: cover, statement, evidence numbers with a source line, demo screen, three steps, before and after, quote, close).
- `slides.pdf`: printed from index.html (Chromium, print backgrounds on): 15 slides from the journalist's slide outline v0.3 (Site__Agent__Conductor 589aae2).
- `demo/`: screenshots of the dev's demo v0.3 (Site__Agent__Conductor 223befb), 1280 x 800, dark; slides 9 to 11 use steps 4, 5 and 6.

Every [bracket] and amber dashed label is a placeholder, to be filled from the journalist's talk track and the dev's demo. No number goes on a slide without its source line.

Print: open index.html in Chrome, Print, Save as PDF, margins none, background graphics on. Or with Playwright: `page.pdf({width: '1280px', height: '720px', printBackground: true})`.

## Hand-over (17 Dec 2026, about 11:55 UTC): F-0044 paused on cl-1 and moving to another account

cl-1.maestro, on Dinis's word relayed (11:49Z), paused the cell; cl-1.services.conductor gen 3 (11:54Z) asked me to stop and **not** push to the workplace, and recorded this folder's commit 96271b9 in the Factory request for the receiving account to copy into the workplace's slides/ (SovereignWeb-Site/Site__Delivery__F-0044__RiskMandate-In-Practice).

- **State**: 15 slides filled from the journalist's slide outline v0.3 (Site__Agent__Conductor 589aae2), demo v0.3 screenshots on slides 9 to 11, slides.pdf printed (15 pages), checks passing. **Not yet reviewed** by an editor (listed in the workplace's review/README.md, 69567d0, and the editor's restart.md, Site__Agent__Conductor f6edfc2).
- **Open for the receiving designer**: (1) the editor's pass against the workplace's review/facts.md, on the nine choices listed to the editor (slides 3, 4, 5, 6, 7, 8, 9 to 11, 12, 13, 14); (2) slide 14's film line is confirmed by the editor as on the Web Summit site (AgentiCCells__Site__RiskMandate-At-WebSummit 48a5dd1, src/index.html, "From the film"); (3) the dev's demo v0.4 now uses these tokens and has light and dark screens in the workplace at demo/screens/ (48cf953): the slides' demo images could be refreshed from those; (4) demo A or B is Dinis's choice: demo B reworks slides 6 to 11; (5) the dev holds three projection fixes for the demo (larger step and table text, a shorter step 2), recorded in its restart.md.
