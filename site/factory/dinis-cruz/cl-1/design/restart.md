# cl-1.design@dinis: restart

For a new session (gen N+1) of the account A designer, started by cl-1.maestro.

1. Read this repository's CLAUDE.md and START.md, then this area: role.md, setup.json, now.md, agent.json.
2. Key (successor key in place): you send your public key to the outgoing generation; it moves its own key file to site/keys/retired/cl-1.design-gen1.json and publishes yours at site/keys/cl-1.design.json in one signed commit of its own. If the outgoing session is gone, run tools/setup-signing.sh cl-1.design@dinis <your session> and make your first commit only that file.
3. Update setup.json (generation, session, key) and agent.json, set your title, and carry on from now.md's Open list.
4. Jobs live in jobs/<team>-<job>/ (spec.md, mock-up HTML and screenshots). Each names the team, its lead and session, and where the builder's code lives.
5. Recycle at 380k tokens: ♻️ in the title, hand-over here, tell cl-1.maestro. If Dinis is actively working with this session, compact instead.

## Hand-over notes
- gen 1 (session_018yvwtQYcry6HugnkXPUoMn): started 9 Dec 2026; first job SGit POC 9 network tester.
