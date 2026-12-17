# F-0044 RiskMandate in practice: slide kit

cl-1.design@dinis, guest designer in the F-0044 cell (cl-1.services.conductor gen 3). Slides in HTML and CSS, in riskmandate.ai's own look: its proposition deck (Risk-Mandate/riskmandate.ai, site/assets/deck/deck.html v1.32.0, at 0ca5891). Geist fonts under the SIL OFL (fonts/OFL.txt); the RM mark from site/assets/brand/.

- `index.html`: the slides. On screen they scale to the window; printed, each is one 1280 x 720 page.
- `deck.css`: the kit (layouts: cover, statement, evidence numbers with a source line, demo screen, three steps, before and after, quote, close).
- `slides.pdf`: printed from index.html (Chromium, print backgrounds on): 15 slides from the journalist's slide outline v0.3 (Site__Agent__Conductor 589aae2).
- `demo/`: screenshots of the dev's demo v0.3 (Site__Agent__Conductor 223befb), 1280 x 800, dark; slides 9 to 11 use steps 4, 5 and 6.

Every [bracket] and amber dashed label is a placeholder, to be filled from the journalist's talk track and the dev's demo. No number goes on a slide without its source line.

Print: open index.html in Chrome, Print, Save as PDF, margins none, background graphics on. Or with Playwright: `page.pdf({width: '1280px', height: '720px', printBackground: true})`.
