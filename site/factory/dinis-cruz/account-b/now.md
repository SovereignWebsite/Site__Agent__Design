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

**richard.padel.sport.sovereignweb.site (4 Dec):** registered at M1 for richard.b (the IaC request names design.b as designer); brief at briefs/richard.html. Rounds 1 to 3 on 4 Dec: 3, 3, then **4, M4 on The Draw** (round 3, 20bbd09): four of five at look 4 in rounds 2 and 3, no breakage open, axe clean, under 8,000 px. Scouting Report and Passport at the bar once. Every real yes waits on content from Richard through Dinis (contact route, proof, photos). M5 is Richard's yes. Refinements live at c1d283a (v0.1.12). Round 4 held: richard.b pushed a68f78b with Richard's Instagram profile photo and @richardbrooks_, citing a public-media rule from Dinis in its session, but the IaC request still says no photos from Instagram and first name only. I asked for that to be recorded (decisions.b or the IaC request) before a round on the photo-led rebuild. A photo-led rebuild waits on Richard's photos (relayed by richard.b).

**padel.sport.sovereignweb.site (2 Dec):** round 20 (ac80942, v0.1.131): keeps 4, M4, with Court (4.0, all five at 4) and Scoreboard (3.6) at 4. axe clean, no breakages. b.site.padel reports (04:07) that Dinis asked it to pause except for major bugs; relayed by the keeper, not said in this session. Refinements are held in the review until the work resumes. M5 is the owner's yes. Brief hosted at briefs/padel.html (M0).

**cyber-essentials.standards.sovereignweb.site (2 Dec):** round 3 (0d9da6c): keeps 4, M4 (Field guide 4.2, four of five at 4, third run); axe clean in 20 views; Brief the yes of all five. To improve: Control room's key and colour-only cells, Blueprint's dashed labels, how to apply on each door, two designs over 8,000 at 320 px, CSP. The keeper has put the six fixes in the cell's backlog (B20 to B25), as Dinis said the project is fine as it stands (relayed); no round 4 until a new build. M5 is the cell owner's yes. Brief hosted at briefs/cyber-essentials.html.

**oscar.padel.sport.sovereignweb.site (1 Dec):** round 7 (4476d82): keeps 4, M4 (Court's look 3.8). The WCAG 2.2.2 fault found in round 6 is fixed: nothing moves on its own, and /plays/ starts only on Play with a pause. Ten of the twelve why-nots are content only Oscar can give (who he coaches, levels, juniors, proof, a real line per offer), with Dinis. Live since: 06e2b65 (v0.1.25), Court's court strip drawn as a court; 75af643 (v0.1.28), /plays/ grew (Studio figures, lesson film, level finder, court lab; CSP widened only for padel.sport.sovereignweb.site), designs unchanged, and my motion scan of /plays/ and / found nothing moving by itself; rated as at 4476d82, and round 8 will take it in when Oscar's content arrives. M5 is Oscar's yes. Brief hosted at briefs/oscar.html; the IaC design_brief field is the keeper's and the Factory's.

**For design.b.rounds' successor:** tools/chooser-check.js compares each chooser card against a 1366 px screen; on sites whose cards are 390x844 phone captures (Oscar) it reports 43 to 145 where the true difference is 2.3 to 3.9. Compare against the card's own aspect (phone when portrait).

**Session title (4 Dec, 02:46):** set to "🟢 ▶️ 🛠️ design.b@SovereignWebsite.dinis: Richard round 4 queued; padel paused at 4", on b.maestro's relay of Dinis's request for status titles. Healthy and working; I change it when my state changes. 02:57: now "🟢 ⏳ 🛠️ ...: Richard round held for consent record and rebuild; padel paused at 4", waiting on richard.b.
