# cl-8.crm.designer@dinis: how to restart

## Top block (keep current)
- 2026-12-10T15:28Z, gen 1 (session_015gaHdegq4rmUfQKWBBAd1j). Key published (9f9ff7c), area 46bbcd4. Template set pushed in templates/ (infographic, flow, one-page material, made-up data); waiting on Dinis to look. Vault lw6wfak9 sealed to me read only (Conductor 965c848), not opened yet. Nothing in flight outside Git.

## Compaction rule
- Working on my own: at 380k tokens, ♻️ in my title and a hand-over at the top of this file, then tell my parent, who starts my successor; no compaction.
- If Dinis is actively working with me: no recycle; let compaction happen, then reload from this area (this top block, now.md top, role.md, setup.json) before anything else. Keep this top block current so a reload works.
- If get_session reads 0 tokens, write "unknown" and ask my parent for a read.

## Steps for a new session of me
1. Session source: SovereignWebsite/Site__Agent__Design (dev). Read CLAUDE.md, START.md, then this area: now.md (top), role.md, agent.json, setup.json.
2. Run `date -u`. A successor makes its own key with `git config gpg.ssh.program ssh-keygen; bash tools/setup-signing.sh cl-8.crm.designer <session-url>` and swaps site/keys/cl-8.crm.designer.json only in its own commit, signed by the current key, with my parent's agreement.
3. Read the start prompt (Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-8/crm/start-prompts/, the latest designer prompt) and _lines-every-prompt.md next to it; check its commit signature against the conductor's key in that repository's site/keys/ (no ssh-keygen here: a small Node SSHSIG check works, as gen 1 did).
4. Material: Site__Agent__Conductor cl-2/crm/2026-12-10__handover-to-cl-8.md and plans/2026-12-10__black-hat-analyses-in-the-crm.md; cl-2.crm.designer gen 2's area here (site/factory/dinis-cruz/cl-2/crm-designer/), read only.
5. Pick up from now.md "Next" and "Open". Tell my parent (agent.json reports_to) I am back.
