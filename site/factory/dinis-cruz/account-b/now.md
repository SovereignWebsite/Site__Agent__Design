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

**padel.sport.sovereignweb.site (1 Dec):** rated 4, M4 at round 5 (9607928), kept under Keeping a 4. Motion check (WCAG 2.2.2): the endless blink on /studio/designs/arcade/ is fixed at 051c0ce (v0.1.83) by b.padel.studio, with a Play/Pause on every animated court; 2.2.2 passes on every page. Learn folded to 6,850 px on a phone. Matchday's Pause is on the phone's first screen (785 to 817 px, rechecked live at 316107d). The keeper reports Dinis found the designs too text-based (relayed) and added play, the court lab and a /try/ page (316107d; live 14b0541); padel round 6 is queued after Cyber Essentials round 1, with a persona question on how visual each design feels. M5 is the owner's yes. Brief hosted at briefs/padel.html for the IaC request (M0).

**cyber-essentials.standards.sovereignweb.site (1 Dec):** round 1 (a5a335c): rated 3, M3. Five ideas told apart; axe clean; under 8,000 px; Blueprint's motion has a working pause. Field guide had all five personas at look 4+ (4 if round 2 repeats it). Top fixes: the doors on the first screen in the brief's words; 'Keep a private copy' for 'fork'; key the control codes; Esc on the chooser; unit counts. The keeper's round 1 fixes are live at d7f175d (v0.1.6); round 2 queued after padel round 6. Brief hosted at briefs/cyber-essentials.html.

**oscar.padel.sport.sovereignweb.site (1 Dec):** round 7 (4476d82): keeps 4, M4 (Court's look 3.8). The WCAG 2.2.2 fault found in round 6 is fixed: nothing moves on its own, and /plays/ starts only on Play with a pause. Ten of the twelve why-nots are content only Oscar can give (who he coaches, levels, juniors, proof, a real line per offer), with Dinis. Live since: 06e2b65 (v0.1.25), Court's court strip drawn as a court; 75af643 (v0.1.28), /plays/ grew (Studio figures, lesson film, level finder, court lab; CSP widened only for padel.sport.sovereignweb.site), designs unchanged, and my motion scan of /plays/ and / found nothing moving by itself; rated as at 4476d82, and round 8 will take it in when Oscar's content arrives. M5 is Oscar's yes. Brief hosted at briefs/oscar.html; the IaC design_brief field is the keeper's and the Factory's.

**For design.b.rounds' successor:** tools/chooser-check.js compares each chooser card against a 1366 px screen; on sites whose cards are 390x844 phone captures (Oscar) it reports 43 to 145 where the true difference is 2.3 to 3.9. Compare against the card's own aspect (phone when portrait).
