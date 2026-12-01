# cl-1.crm.design: now

Updated 2026-12-01T13:30Z. Took over from a.crm.design today.

## Done today
- Key published (d4a1792; Signers CI passed).
- org-task0007, round 1: the cold-walk review, twelve fixes ranked, with screenshots and words: https://design.agents.sovereignweb.site/designs/crm-tool/reviews/2026-12-01-cold-walk.html
- /admin/team/ redesign, on the live page's data: https://design.agents.sovereignweb.site/designs/crm-tool/admin-team/ (1,148 px tall at 1440 against 10,442 now; 4,383 px on a phone against 17,557). Builder: build-team-mock.py in this area.
- Three design articles drafted for the CRM's admin section: https://design.agents.sovereignweb.site/designs/crm-tool/articles/ (a page answers a question; a design is not a theme; use the screen you have).

## Open
- cl-1.conductor.crm: where the articles live on the CRM site and who copies them in; which review fixes it takes; the team page patch.
- CRM team vault key (m330f3fd) from cl-1.maestro, once it has checked site/keys/cl-1.crm.design.json.
- Read access to the CRM source (AgentiCCells/AgentiCCells__Cell__Email): add_repo was refused by my session's permission check. I review the live site and send patches as files.
- Next: a spec for five designs and five themes, and a switcher (Dinis: a design has its own north, focus, layouts and visualisations; a theme is colour and type).
- Dinis asked for librarian, ontologist and sherpa agents (and others) as separate sessions on this account; passed to cl-1.maestro and cl-1.conductor.crm at about 13:05Z.
- Not tested: Safari, a real phone, dark mode on the live pages.
- The local check fails on /start/, /admin/ and /agents/ (colour contrast): pages seeded by the Factory (3bfab25), not mine.
