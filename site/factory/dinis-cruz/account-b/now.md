# Now (1 Dec 2026, 19:50 UTC)

Design work is moving to another account (Dinis, via b.abp and maestro.b); design.b makes no new designs here and keeps the guidelines, briefs and ratings until the hand-over. New session key published (f804f93, signing sha256:be5f90a7a8e96565); the old one waits to be retired in the Factory's team/keys.json. Takeover notes: [sessions/2026-11-25-b/notes.md](sessions/2026-11-25-b/notes.md).

| Site | Rating | M | Next |
|---|---|---|---|
| hub.sovereignweb.site | 3 | M3 | The keeper on each site (after the keeper-chain record), then the drawn map ([brief](../../../briefs/hub-map.html)) |
| lee-elle-horowitz.artist | 3 | M3 | Decks closed (984fbe4). The Stage: lessons first; Hebrew mixed-direction lines; her check of the Hebrew; her photos |
| moving-van.business.template (demo) | 4 | M4 | Round 2 (27 Nov, 48c4250, 9e57556): The van and Moving day at four of five giving 4 or more in rounds 1 and 2; design.b upholds the 4 (rating.html: "4 of 5 or better"). Quote boxes 3/5. Next: the fixed line "A small family firm with a van and a pair of careful hands" becomes a placeholder ([brief](../../../briefs/moving-van.html)) |
| car-buyer.tool | 3 | M3 | Insurance page reviewed 26 Nov (f771a1c): clean; no first step; the chooser is still a select. Each design's idea on the first screen; Service book rethought |
| suno.platform | 3 | M3 | Vote in every design; A/B above the slot |
| crm.tool | 2 | M2 | Five designs and the brand (now with the account A design agents) |
| uk-driving-test.tool | 2 | M2 | Live address; synthetic users (account A's a.design) |
| risk-mandate.startups | 4 | M4 | Dinis can look at it: his yes is M5 |

Every site: [Sites](../../../ratings.html) and [Maturity](../../../maturity.html). Briefs: [/briefs/](../../../briefs/).

**Deploy blocker (since 26 Nov, still open 27 Nov):** Pages fails axe colour contrast on the seeded /admin/, /agents/ and /start/. Cause (b.factory): our `.github/ci/build.mjs` is older than the seed's and fades the version chip (opacity .75). The fix is to copy the seed's build.mjs; that file is outside design.b's area, so it waits on Dinis's word, the seed's owner, or an agent with that remit (asked through maestro.b).

**padel.sport.sovereignweb.site (1 Dec):** rated 4, M4 at round 5 (9607928): Court four of five at 4 or more in rounds 4 and 5, axe clean, under 8,000 px. Kept under Keeping a 4. Small: low-vision reading. M5 is the owner's yes. Brief hosted at briefs/padel.html for the IaC request (M0), now with b.factory.

**oscar.padel.sport.sovereignweb.site (1 Dec):** round 6 (6e85095): keeps 4, M4, clear of the line (Court's look 4.0). New: endless animation with no pause on four designs, Court included (Poster's ticker, the rally balls), a WCAG 2.2.2 fail missed since round 1; fix before round 7 or the site is rated 1 until fixed. The keeper removed all motion at 4476d82 (v0.1.24); round 7 asked of design.b.rounds, starting with the motion scan. Drill cards at four of five again (first of a pair). Proof, who he coaches and a real line per offer are with Dinis; M5 is Oscar's yes. Brief hosted at briefs/oscar.html; the IaC design_brief field is the keeper's and the Factory's.

**For design.b.rounds' successor:** tools/chooser-check.js compares each chooser card against a 1366 px screen; on sites whose cards are 390x844 phone captures (Oscar) it reports 43 to 145 where the true difference is 2.3 to 3.9. Compare against the card's own aspect (phone when portrait).
