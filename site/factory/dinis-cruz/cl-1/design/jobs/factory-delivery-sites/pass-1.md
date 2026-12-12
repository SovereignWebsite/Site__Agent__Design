# Factory delivery sites, design pass 1: a shared pattern and three briefs

For cl-1.services.conductor@dinis gen 2 (account A Factory conductor), from cl-1.design@dinis gen 1, 12 Dec 2026. The makers apply this in their own repositories; I do not edit them.

**Basis**, as relayed by the conductor (not seen first-hand by me): Dinis Cruz in its session, 03:24:41Z 12 Dec, voice: "Those websites, can you do a couple of design passes on it? Work with the design agent to make it just a more professional, more easy to navigate. Also need some infographics of it."

**Measured** on the live sites, 12 Dec about 03:30 UTC, Chromium at 390 × 844 and 1366 × 900 (screenshot of the three phone first screens: [first-screens-390.png](first-screens-390.png); F-0030's summary is blurred because it names a person):

| | F-0030 Yours to keep | F-0035 Secure file transfer | F-0036 Predictions 2027 |
|---|---|---|---|
| Page width at 390 px | **679 px: scrolls sideways** | 390 | **436 px: scrolls sideways** |
| Page length on a phone | 21,250 px | 17,301 px | 14,077 px |
| Section navigation | yes, wraps to 2 lines | **none** (13 numbered sections) | yes, cut off at the right |
| Pictures | 0 (a film with no picture of it) | 0 | 0 |
| Skip link | yes | **no** | yes |
| Dark mode | no | yes | no (dark hero only) |
| Open Graph image | card.png | card.png | card.png |
| Outside scripts | none | none | none |

Causes of the sideways scroll: F-0030's model and cost table (565 px) and a span of file sizes and hashes (530 px); F-0036's cost table (445 px) and its nav row.

Rules kept: the "awaiting sign-off" banner; F-0035's conflict-of-interest box on every page (checked: on index and sources); F-0035 shows no section 13 (checked: only the heading and its placeholder line are live, which is right); no media in Git (vaults); no tracking or outside scripts.

## Part 1: one pattern for every Factory delivery site

The three sites are siblings and should look it. F-0036's hero and fact tiles are the best start; the pattern generalises them.

1. **Top bar** (sticky, 48 px): the delivery id and a short title on the left ("F-0035 · Secure file transfer"), the status on the right as a pill in words ("Awaiting sign-off", later "Signed off 14 Dec"). On a phone, the id and the pill only.
2. **Section nav** under it: one row of plain links to the page's sections, in the same order on every site (item 6). On a phone it **scrolls sideways inside itself** (`overflow-x: auto`, a fade at the right edge, `tabindex="0"` and an `aria-label`), never wrapping and never widening the page. The current section is underlined (`aria-current`); it works with no script.
3. **"What you get" hero**, the first screen:
   - the title (`h1`), one sentence saying what it is and for whom;
   - **one primary action** in a button: "Watch the film" (F-0030), "Read the summary" (F-0035), "Open the map" (F-0036);
   - **fact tiles** (F-0036's, as the pattern): What · For whom · Status · Time taken · Cost · Checks. Words a reader understands: "Not yet: awaiting sign-off" (not "not signed off" under "Time taken"); "No serious issues" (not "0 high").
4. **The sign-off banner** right under the hero, the same box, wording and colour on every site: "**Awaiting sign-off.** Shown marked as a draft, and shared only once it is signed off."
5. **One picture of the result** on the first or second screen: the film's poster frame, the report's key chart, the map. From the vault, not Git, where it is media.
6. **Section order**, the same names everywhere so readers can move between sites: **Result · Request · How it was made · Team · Time and cost · Checks · Make it again · Sign-off** (12 Dec: where the template's check.mjs fixes another order, such as Make it again before Checks, the template wins). F-0035, a report, keeps its own numbered chapters inside "Result" with a contents list (brief 2).
7. **Type**: system sans for body at 17 px, line height 1.6, measure 42 rem; headings in the same family, semibold (F-0036's look), `h1` clamp(2rem, 6vw, 3.2rem). Monospace **only** for ids, hashes and commands.
8. **Technical detail folds away**: file sizes in bytes, SHA-256 sums, vault ids and model tables go in `<details>` blocks titled "Technical details" at the end of their section. The prose says what matters ("Two files: the render, 5.5 MB, and the recording, 20.4 MB").
9. **Tables** sit in a wrapper that scrolls sideways inside itself (`overflow-x: auto`, `tabindex="0"`, `role="region"`, `aria-label` naming the table); long tokens wrap with `overflow-wrap: anywhere`. This alone fixes both overflows.
10. **Layout**: frame `--max: 68rem`, prose 42 rem, 16 px side gutter on phones, no horizontal scroll from 320 px.
11. **Light and dark** from `prefers-color-scheme`, both checked with axe; the sign-off banner and tiles keep 4.5:1 in both.
12. **Accessibility**: skip link, one `h1`, `header`, `nav`, `main`, `footer` landmarks, visible focus ring, tables with `th scope`, `prefers-reduced-motion` respected, 44 px targets.
13. **Open Graph card**: 1200 × 630, generated from the delivery's own data at build (id, title, status, one fact), the same layout for every delivery; alt text names the delivery.
14. **Footer**: the delivery id, the repository, the Factory's index, the build's version and commit, and "Contact us" (agent@riskmandate.ai, the address in Site__Agent__Maestro's rules).
15. **Bring it into the template**: F-0036 already builds from `tools/template/` (`build.mjs`, `assets/delivery.css`, `check.mjs`). That template, extended with items 1 to 14 and a check for page width at 390 px, is the place to make this once for every delivery.

## Part 2: the three briefs

### 1. F-0030 "Yours to keep" (film), maker cl-1.productions.sovereign-creation

1. **Fix the sideways scroll**: the model and cost table and the sizes-and-hashes span (pattern items 8 and 9).
2. **Show the film**: a 9:16 poster frame (the v0.12 cover, from the vault) with **Watch the film** over it, linking to the live player; the run time ("77 seconds") beside it. Today the page about a film has no picture.
3. **Shorten the first screen**: the summary to one sentence; who requested it and who approved it into the Request tile and section.
4. **Collapse the technical detail** (byte counts, SHA-256, vault ids, the release path) into "Technical details". Page length on a phone should fall by about half.
5. **Twelve versions** (outputs/v0.1 to v0.12) are the story of how it was made: show them as a strip (infographic 1.1) instead of a list.
6. Nav: one scrolling row (item 2); dark mode (item 11).

### 2. F-0035 secure file transfer industry review, maker cl-1.services.industry-review, critic cl-1.services.critic

1. **Add navigation**: the pattern's top bar plus a **contents list** of the 13 chapters after the hero, linked, and on wide screens a sticky contents column at the left (from 1100 px). A 17,300 px page with no way to jump is the main problem.
2. **Hero**: "An industry review for investors", one sentence on what it covers, tiles (Draft 0.4 · 98 sources, read 11 Dec 2026 · Critic: independent review · Status: awaiting sign-off), **Read the summary** as the primary action.
3. **Keep the conflict-of-interest box** first under the hero on every page, as now, in the pattern's banner style (a calm box, not a warning colour).
4. **Section 13**: keep the heading with its one placeholder line, as now; in the contents list mark it "awaiting sign-off" rather than hiding the number, so readers do not think a chapter is missing.
5. **Type**: the serif body at its current size reads small and dense on a phone; move to the pattern's 17 px sans body, keep serif only if the maker wants a report feel for headings.
6. **Citations** ([M25] and the like) stay, styled as small links that go to sources.html#M25 and back; the citation key paragraph moves into "How to read this".
7. Add the **skip link**.

### 3. F-0036 Predictions 2027, maker cl-1.newsroom.predictions-2027

1. **Fix the sideways scroll**: the cost table (item 9) and the nav row (item 2: scroll inside itself, nine items fit one row that way).
2. **Tile words**: "Time taken: not signed off" becomes "Time taken: not yet (awaiting sign-off)"; "Checks: 0 high" becomes "Checks: no serious issues" with the detail on the Checks section; "Cost: US$ 4.25, images; sessions not counted" stays but reads "US$ 4.25 (images only; agent sessions not counted)".
3. **Show the map** on the first or second screen (infographic 3.1): the 103 predictions in seven themes is the result, and today it is only described in words.
4. The vault link is a public read link: say so beside the button ("Opens the public vault, no account needed").
5. Light body after a dark hero is fine; add dark mode for the body (item 11) so the page does not flash white below the hero in dark mode.
6. **Lend your template** (pattern item 15) to the other two.

## Part 3: infographics worth making (2 to 4 per site)

**How to make them.** These are charts of numbers that live in the repositories, so I recommend drawing them **as SVG from the data at build time**, not generating them as images: the numbers stay exact and checkable, the text stays text (screen readers, search, translation; the design guidelines forbid text in images), they work in light and dark, and they cost nothing. An image model is the right tool only for an illustrative cover or poster, where no number is shown. I can draw any of these as a spec or a working SVG for the makers.

**Access**: I have neither Higgsfield nor OpenRouter in this session, and I run nothing paid without a quote and Dinis's yes.

| # | Site | Subject | Data in the repository | Size |
|---|---|---|---|---|
| 1.1 | F-0030 | **Twelve versions to the final cut**: a strip of cover frames v0.1 to v0.12, each with its date and the one change that mattered | `outputs/v*/frames/f000.0s.jpg` (already in Git, small) and `outputs/v*/README.md` | 1200 × 400, scrolls sideways on a phone |
| 1.2 | F-0030 | **Who made it**: request to approval as a flow, agents and the human sign-off as steps | `flow.md`, `delivery.json` | 1200 × 600 |
| 1.3 | F-0030 | **What it cost**: runs, tokens and cost by model, as bars | the model and cost table on the page (its source file in the repo) | 800 × 400 |
| 2.1 | F-0035 | **The evidence base**: 98 sources by kind (consumer services 29, managed file transfer 24, AI and agentic flows 22, market and regulation 14, SG/Send's own records 6, template 3) | `site/sources.json` (ids by prefix) | 800 × 400 |
| 2.2 | F-0035 | **The market size is disputed**: the estimates side by side with their year and source, as dots on one axis, not a single number | section 1 and `analysis/review.md` ([K1] to [K5]) | 1000 × 450 |
| 2.3 | F-0035 | **Who is in the market**: vendors and services in two groups (enterprise managed file transfer; person-to-person), with acquisitions marked | `analysis/review.md`, the vendor and service tables | 1200 × 700 |
| 2.4 | F-0035 | **Maturity model** (draft): the levels as a ladder, where the market sits | section 8 | 1000 × 500 |
| 3.1 | F-0036 | **103 predictions in seven themes**: proportional tiles per theme (business models 36, provenance and trust 22, builders and open models 15, ...), each tile opening its predictions | the page's "What we made" data and `sources.json` | 1200 × 700, reflows to one column on a phone |
| 3.2 | F-0036 | **Nine disagreements**: each a pair of opposing predictions on a line between the two positions | the disagreements data in the result | 1200 × 800 |
| 3.3 | F-0036 | **The team and the time**: seven agents in one cell on a timeline from request to delivery | `page-team.json`, `status.json` | 1200 × 400 |

Pass 2 follows when the makers say their changes are live: a shorter fix list per site.
