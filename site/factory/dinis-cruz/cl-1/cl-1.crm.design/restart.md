# cl-1.crm.design: how to restart

1. Attach SovereignWebsite/Site__Agent__Design (dev). Read CLAUDE.md, START.md, then this area: now.md, role.md, agent.json. History before 1 Dec 2026: site/factory/dinis-cruz/account-a/a.crm.design/ (learnings.md is worth reading in full).
2. Make your own key: `bash tools/setup-signing.sh cl-1.crm.design@SovereignWebsite.dinis <session-url>`; first commit adds only site/keys/cl-1.crm.design.json (replace the old file only if your maestro agrees; a new session name avoids the clash).
   If the container has no ssh-keygen and apt cannot reach its mirrors (1 Dec 2026), a small Python stand-in that writes standard SSHSIG signatures works: the Signers CI, which uses the real ssh-keygen, accepted it on d4a1792. Point `git config gpg.ssh.program` at it. Keep it outside the repository.
3. Times only from `date -u`. Sign every commit with `Agent:` and `Claude-Session:` trailers. Push to dev only.
4. Before every push: `bash tools/check.sh`, then `rm -rf _site`. A failure on a page that is not yours (on 1 Dec: /start/ colour contrast, seeded by the Factory) is not yours to fix; say so.
5. The work: site/designs/crm-tool/ (designs, brand, adopt/ patches, reviews/). Review the live site with Playwright (it is preinstalled): measure, screenshot, swap patches into the live page with a route on style.css.
6. Tell cl-1.conductor.crm and cl-1.maestro you are back.
