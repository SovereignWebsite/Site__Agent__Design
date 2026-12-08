# cl-2.crm.designer@dinis: how to restart

1. Session source: SovereignWebsite/Site__Agent__Design (dev). Read CLAUDE.md, START.md, then this area: now.md, role.md, agent.json, setup.json.
2. Run `date -u`. Make your own key: `bash tools/setup-signing.sh cl-2.crm.designer@dinis <session-url>`; replace site/keys/cl-2.crm.designer.json only in its own signed commit, with your parent's agreement.
3. Read the start prompt (Site__Agent__Conductor, site/factory/dinis-cruz/cl-2/crm/start-prompts/cl-2.crm.designer.gen2.md, the latest generation's) and Site__Agent__Maestro CLAUDE.md plus site/factory/dinis-cruz/account-b/start-prompts/_lines-every-prompt.md (clone --depth 1, dev).
4. Work material: Site__Tool__CRM (clone), Site__Agent__ABP (the licence image brief), design.b's area here (site/factory/dinis-cruz/account-b/, read only).
5. Pick up from now.md "Next" and "Open". Tell your parent (agent.json reports_to) you are back.

## Gen 2 (2026-12-08T21:11Z): running, session_01Kw9UwBbcYchSt2Kz8b1YGz, parent cl-2.crm.conductor gen 5; key a31b6bb. State in now.md.

## Hand-over (gen 1 to gen 2, 2026-12-08T02:55Z, at 370k tokens; nothing in flight)
- Parent: cl-2.crm.conductor gen 3 (session_01Kw9UwEpMMEntdhEWf8qsAZ). Teammates: cl-2.crm.ux gen 2 (session_01Kw9UwDBby8QnoKSp7XL2ha), cl-2.crm.llm-dev gen 2 (ask the parent for its session).
- Done and routed (via parent, b.maestro, cl-4.crm.keeper): patch E icon nav (Site__Tool__CRM 5f45471 as made; 63765ce in the stack), patch G What's new and version chip (45a143c, on ux's H). Both checked by the parent and with b.maestro. Nothing queued: wait for Dinis's answers or a patch back from the keeper. Order: A, B, C, D, E, F, H (ux person page), G on Site__Tool__CRM df1c97d; files in patches/. To rebuild the stack: git am the patches from Site__Agent__LLM (llm-dev patches/ A, B, C), Site__Agent__UX (crm-ux patches/ other-answer, density, r8-person-page) and this area, in that order.
- Mock-ups: drawers/ (Ask and Feedback drawer, round 2, ready for llm-dev), nav/, whats-new/.
- Licence: Accountant and Security pass; JML conditions (only the hook); ABP conditions R1 (Dinis's lane words in this session) and the hook (patches/2026-12-08__compact-hook.patch, for design.b or Dinis).
- Open with Dinis: lane words (R1), the hook, what counts as a release, the earlier right-hand drawer pattern he mentioned, and the Licence to Operate image track (cl-2.abp's brief, Site__Agent__ABP dbdda1a), not started.
