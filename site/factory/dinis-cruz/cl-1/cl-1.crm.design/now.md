# cl-1.crm.design: now

Updated 2026-12-01T14:04Z. Took over from a.crm.design today.

## Done today
- Key published (d4a1792; Signers CI passed).
- org-task0007, round 1: the cold-walk review, twelve fixes ranked, with screenshots and words: https://design.agents.sovereignweb.site/designs/crm-tool/reviews/2026-12-01-cold-walk.html
- /admin/team/ redesign, on the live page's data: https://design.agents.sovereignweb.site/designs/crm-tool/admin-team/ (1,148 px tall at 1440 against 10,442 now; 4,383 px on a phone against 17,557). Builder: build-team-mock.py in this area.
- Three design articles drafted for the CRM's admin section: https://design.agents.sovereignweb.site/designs/crm-tool/articles/ (a page answers a question; a design is not a theme; use the screen you have).

- The issues ledger: site/designs/crm-tool/issues/issues.json (23 entries; org-task0031), shared with cl-1.crm.librarian (guide) and cl-1.crm.ontologist (graph), who join on principle_id.
- Five designs, five themes spec (agreed): site/designs/crm-tool/designs-and-themes.html. The Board patch, tested in the live app: site/designs/crm-tool/adopt/the-board/.
- Articles as entries for /articles/: site/designs/crm-tool/adopt/articles/entries.json (queued with cl-1.crm.admin-dev).

## Next
- The You page redesigned as a whole (8 of 21 issues sit on it), then an article on p-one-path-one-set-of-words; theme renames; The Board's company page.

## Open
- cl-1.conductor.crm: where the articles live on the CRM site and who copies them in; which review fixes it takes; the team page patch.
- CRM team vault key (m330f3fd): received and verified (sealed by maestro.a-account-a); held in this session only.
- Read access to the CRM source (AgentiCCells/AgentiCCells__Cell__Email): add_repo was refused by my session's permission check. I review the live site and send patches as files.
- Dinis asked for librarian, ontologist and sherpa agents (and others) as separate sessions on this account; passed to cl-1.maestro and cl-1.conductor.crm at about 13:05Z.
- Not tested: Safari, a real phone, dark mode on the live pages.
- This site has not deployed since 2026-11-25T22:35Z: the build's version chip fails contrast (3.58:1) on /start/, /admin/, /agents/ (Factory seed 3bfab25, design.b's to fix). Fix sent via cl-1.maestro and maestro.b; waiting on design.b or Dinis.
