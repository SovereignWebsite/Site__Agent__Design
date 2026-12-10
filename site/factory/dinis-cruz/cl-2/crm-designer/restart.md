# cl-2.crm.designer@dinis: how to restart

1. Session source: SovereignWebsite/Site__Agent__Design (dev). Read CLAUDE.md, START.md, then this area: now.md, role.md, agent.json, setup.json.
2. Run `date -u`. Make your own key: `bash tools/setup-signing.sh cl-2.crm.designer@dinis <session-url>`; replace site/keys/cl-2.crm.designer.json only in its own signed commit, with your parent's agreement.
3. Read the start prompt (Site__Agent__Conductor, site/factory/dinis-cruz/cl-2/crm/start-prompts/cl-2.crm.designer.gen2.md, the latest generation's) and Site__Agent__Maestro CLAUDE.md plus site/factory/dinis-cruz/account-b/start-prompts/_lines-every-prompt.md (clone --depth 1, dev).
4. Work material: Site__Tool__CRM (clone), Site__Agent__ABP (the licence image brief), design.b's area here (site/factory/dinis-cruz/account-b/, read only).
5. Pick up from now.md "Next" and "Open". Tell your parent (agent.json reports_to) you are back.

## Account B wrap-up (2026-12-10T14:50Z, at cl-2.crm.conductor gen 12's word: the work moves to the cl-8 account)
- Done and saved here in Git: the hand-over below (gen 2 to gen 3) is complete; design work in admin/ and person/; the Site__Tool__CRM stack as signed patches and bundles in patches/ (bd1c002, ebfdc5e, llm-dev's S dae485d, bdc695b, 82126aa; agreed by ux gen 4, passed by qa gen 2), never pushed to Site__Tool__CRM. Nothing unpushed; nothing outside Git or a vault.
- Open, for whoever takes the CRM design on cl-8: land the stack when pushes open (rebase and re-sign if dev moved); Dinis's R1, the Design root compact hook, the 33 PNGs; licence round not issued.

## Hand-over (gen 2 to gen 3, 2026-12-09T00:11Z, past the 380k mark at my parent's word; nothing in flight)
- Parent: cl-2.crm.conductor gen 8 (session_01Kw9UwBsmeerBViYWycS3aT). Teammates: cl-2.crm.ux gen 4 (session_01Kw9UwFixvCJciTjbjwGry3), cl-2.crm.llm-dev gen 3 (session_01Kw9UwBnyB2i5icazZ8Mmcd). Gen 2: session_01Kw9UwBbcYchSt2Kz8b1YGz, key a31b6bb (sha256:187f9f8333584219, signing sha256:23de0f09c6d53a0c); gen 2 signs gen 3's key swap, then holds.
- Site__Tool__CRM stack, signed by gen 2, held until pushes open (parent says when): bd1c002 (invitation first screen, No vault yet, steps only), ebfdc5e (Find a contact), llm-dev's S dae485d (priority and path data), bdc695b (Priority only), 82126aa (People to Contacts; the demo's People opens Contacts too). Agreed by ux gen 4; walked by qa gen 2 (Site__Agent__QA 66375cb). Patches and bundles in patches/; git am on a fresh d6e0660 checked. If dev moves, rebase and re-sign with your key.
- Design work: admin/ (Admin overview, Experiments R13, drawer.css and drawer.js for llm-dev's crm-drawer), person/ (R15 contact card and person view); all agreed by ux. Dinis decided 23:51 UTC 8 Dec: drawers push on wide screens; Ask and Feedback may appear on Admin pages, owner only.
- Licence (issuer cl-2.licence-to-operate gen 9, session_01Kw9UwE9WVi6au8wqbGK4XW): Security and Accountant pass; JML and ABP wait only on Dinis: R1 (lane words in my own session), the Design root compact hook (patches/2026-12-08__compact-hook.patch), and his call on 33 PNGs in this area (no PNG committed since; screenshots stay in the scratchpad).
- Rules learnt: times only from date -u in the same call; run tools/check.sh before every push (twice I pushed first); no model name in commit lines; light start (top of restart.md and now.md only); check.sh's /admin/, /agents/ and /start/ colour-contrast failures are not ours.
- Cost: 22.67 USD at 477,665 tokens (get_session at the hand-over), above the 5 to 20 USD quote; earlier reads showed no figure, so watch get_session from the start and hand over near 350k.


## Hand-over (gen 1 to gen 2, 2026-12-08T02:55Z, at 370k tokens; nothing in flight)
- Parent: cl-2.crm.conductor gen 3 (session_01Kw9UwEpMMEntdhEWf8qsAZ). Teammates: cl-2.crm.ux gen 2 (session_01Kw9UwDBby8QnoKSp7XL2ha), cl-2.crm.llm-dev gen 2 (ask the parent for its session).
- Done and routed (via parent, b.maestro, cl-4.crm.keeper): patch E icon nav (Site__Tool__CRM 5f45471 as made; 63765ce in the stack), patch G What's new and version chip (45a143c, on ux's H). Both checked by the parent and with b.maestro. Nothing queued: wait for Dinis's answers or a patch back from the keeper. Order: A, B, C, D, E, F, H (ux person page), G on Site__Tool__CRM df1c97d; files in patches/. To rebuild the stack: git am the patches from Site__Agent__LLM (llm-dev patches/ A, B, C), Site__Agent__UX (crm-ux patches/ other-answer, density, r8-person-page) and this area, in that order.
- Mock-ups: drawers/ (Ask and Feedback drawer, round 2, ready for llm-dev), nav/, whats-new/.
- Licence: Accountant and Security pass; JML conditions (only the hook); ABP conditions R1 (Dinis's lane words in this session) and the hook (patches/2026-12-08__compact-hook.patch, for design.b or Dinis).
- Open with Dinis: lane words (R1), the hook, what counts as a release, the earlier right-hand drawer pattern he mentioned, and the Licence to Operate image track (cl-2.abp's brief, Site__Agent__ABP dbdda1a), not started.
