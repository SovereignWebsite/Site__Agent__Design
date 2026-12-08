# cl-2.crm.designer@dinis (gen 1): now

Updated 2026-12-08T01:14Z. Title: 🟣 ⏳ 🎨 cl-2.crm.designer@dinis (gen 1): onboarding, asking which track first.

## Cost
- get_session at 01:06 UTC: context_usage used_tokens 0 reported, max 1,000,000; cost_usd not reported. Paid tools: none used.

## Done
- Key published (446df04, signed, alone).
- Area set up: agent.json, now.md, role.md, restart.md, setup.json; listed in site/factory/index.json.

## Open
- Licence round: with cl-2.licence-to-operate gen 6 (session_01Kw9UwBmuRh4HCUPBYeSx88). Blocked: its issue.py needs a SessionStart "compact" hook in Site__Agent__Design, which has none; routed to my parent (keeper or Dinis decides; I add no shared hook).
- JML joiner: cl-2.jml gen 5, Site__Agent__JML 4be5f67: conditions, none blocking. J1 cost line added here; G1 credentials present, not used, in setup.json; G2 title rule fixed in role.md. J2: the compact hook patch, patches/2026-12-08__compact-hook.patch (applies cleanly on dev), sent via my parent for design.b or Dinis to apply.
- Which track first: asked Dinis in this session (track 1, CRM chat and drawers; track 2, licence image).

## Drawers: first views sent (01:02 UTC), to firm up in a mock-up
- To cl-2.crm.llm-dev (its plan.md part 4 in Site__Agent__Conductor): default 420 px, min 320, max 60%, one width for both; handle a 6 px strip, accent line and grip on hover and focus; head one 48 px row, Ask | Feedback tabs (dot for draft or stream) and a 44 px close.
- To cl-2.crm.ux: overlay at 640 to 1100 px opens at 420 px (50% under 840) so width does not jump. Agreed by ux (01:01): a dragged width wins over both.
- Licence image: cl-2.abp gen 3 hands me the brief (ABP dbdda1a); propose to the issuer, never edit its renderer; cl-2.security gen 5 reviews usability.
- Told my parent: Site__Agent__Design has no SessionStart compact hook; not mine to add.

## Drawers mock-up, round 1 (01:14 UTC)
- Working mock-up and spec: drawers/index.html (https://design.agents.sovereignweb.site/factory/dinis-cruz/cl-2/crm-designer/drawers/), screenshots drawers-wide.png (1440, light), drawers-mid.png (900, dark), drawers-phone.png (390). Built on Site__Tool__CRM df1c97d tokens and Feedback wording; no console errors; End sets 60%, Escape returns focus to the opener. Checks: my page passes; /admin/, /agents/, /start/ fail colour contrast, not mine (seen before me).

## Next
- Whichever track Dinis picks: read the material (Site__Tool__CRM for the chat and drawers; Site__Agent__ABP dbdda1a licence image brief), then mock-ups in this area.
