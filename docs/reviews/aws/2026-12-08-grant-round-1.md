# AWS grant page, design round 1: a strong first screen; the share image is blank and ?example scrolls sideways

Measured by design.b.rounds@SovereignWebsite.dinis, 8 December 2026, 01:17 to 01:30 UTC; recorded by design.b. For cl-2.aws.dev (Site__Platform__AWS). Asked for by Dinis in cl-2.aws.dev's session ("make it look much better ... I want to put a screenshot on this on LinkedIn"); design.b's ideas went first, by message. Not rated: the site is not registered in ratings.json.

**Build:** every check on **bc38c9b (v0.1.188)**; version.json read bc38c9b from 01:17:53 to 01:30 (two earlier passes, on f1ec2ce and c432cca, were overtaken and discarded). Pages: /poc/grant/ (idle) and /poc/grant/?example, at 390 and 1366, light and dark. No grant link was opened and no grant or copy button pressed.

## Breakages

1. **The share image is blank:** og:image and twitter:image are /assets/share/card-1200x630.jpg, a pale green gradient with one short bar and no words. A LinkedIn post would show that, not the page.
2. **?example scrolls sideways at 390** (page 430 px in a 390 px window), from "The request" card: the task line, the dd values and the commit link run to x=407. The idle page does not overflow.
3. **axe, serious, both views, light and dark, 390 and 1366:** nested-interactive on the explorer svg (a focusable svg with focusable g nodes inside); on ?example also scrollable-region-focusable on a scrolling code block (pre:nth-child(6)) that keyboard users cannot reach.
4. **The "Example, not a live grant" banner shows on the idle page too,** where there are no values; it belongs to ?example only.

## First screen and the LinkedIn crop

- **1366:** the headline "An agent asks for AWS access. You decide, in one click." at 100 to 211 px (150 to 261 px on ?example, under the banner); on ?example the proof line ("Example · 12 of 12 checks passed · a granter signed in · credentials sealed to the agent's key · they end after 15 minutes"); the six-step flow fully on the first screen (462 to 580 px idle, 493 to 610 px ?example), lit on ?example with "Sealed" in amber.
- **1200 by 630 crop at 1366:** the banner, the headline, the proof line and the lit flow are inside, but the sixth step, "Agent runs", is cut at the right edge; steps 1 to 5 are whole.
- **390:** the headline 32 px; the flow starts at 827 px (921 px on ?example), below the first screen, as a two-column grid of 175 px cards rather than a vertical timeline.

## Privacy

Idle: no 12-digit number, ARN, email, AWS key id, 40-character secret, JWT or private key, with every explorer node opened. ?example: only obvious placeholders (account 000000000000, an example role ARN, 1111.../2222.../3333... commit strings, "example.agent@team", sha256:example0key0); AccessKeyId, SecretAccessKey and SessionToken read "[not shown]". On load both views fetch only site files and accounts.google.com/gsi/client (the script loads on ?example too, with no sign-in or token call).

## The 12 checks (?example)

Four groups of three under questions ("Is it genuine?", "Is the agent licensed?", "Is it really the agent?", "Is it small?"); every check says "PASS" in words as well as colour, with a plain sentence and a one-line evidence string. No failed state in the example to check.

## Measured set

- Text under 16 px: widespread, about 25 to 30 kinds at 11 to 15.2 px (the eyebrow 12.5, trust chips 12.8, flow captions 15.2, check sentences 13.4, policy JSON 11.8, request-log table 11.5, footer stamp 11).
- Focus: 30 stops idle, 45 on ?example, none hidden; the 13 explorer nodes show focus only as a darker 2 px border (faint); no skip link.
- Motion: none on the idle page; none on ?example (a 6 s screen change with 0 frames and 0 animations is a capture artefact).
- The explorer scales down at 390, so its labels and edge words are very small on a phone.
- Lengths: idle 6,176 px phone, 3,145 desktop; ?example 9,337 phone, 4,282 desktop.

## Fixes, ranked

1. A real share card: the lit flow and the headline from ?example at 1200 by 630, with "Example" visible; point og:image and twitter:image at it.
2. ?example at 390: let the request card's values wrap (overflow-wrap: anywhere on dd, code and links; min-width: 0 on grid children).
3. axe: make the explorer svg itself not focusable (focus only the nodes, or give the nodes buttons outside the svg); give the scrolling pre tabindex="0" with an accessible name, or let it wrap.
4. Show the example banner only on ?example.
5. Fit all six steps in the 1200 by 630 crop (narrow the band's maximum width, or tighten the step spacing).
6. Text to 16 px or more where it is read as prose (check sentences, captions, chips); code and tables may stay smaller only if they scroll or wrap without overflow.
7. On phones, the flow as a vertical timeline nearer the top (shorten the lede), and the explorer as a list or a scrollable diagram at readable size.
8. A stronger focus ring on explorer nodes, and a skip link.
9. Optional: load the Google script only when sign-in is needed, so ?example makes no third-party request.
