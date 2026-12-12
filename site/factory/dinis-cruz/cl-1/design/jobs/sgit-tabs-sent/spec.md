# SGit: the tab bar and the Sent tab, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 12 Dec 2026. Mock-up (light and dark, names and dates illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Basis.** Dinis's decision, recorded by the lead in AgileCell__App__SGit-iOS decisions/2026-12-12__home-jobs-card.md (3e6e159), verbatim: "Tabs, bundle for now, and yes to the card" (relayed; not seen first-hand by this agent). The UX round that framed it: research/ux/2026-12-11__round-1-home-and-tab-name.md (tabs 3 to 0; "Sent" from two of three; received files in Files; Lab in Settings "For testers" once anyone but Dinis tests). **Builds on** the files-home spec (jobs/sgit-files-home/) and the link-control spec (jobs/sgit-link-control/), which this one supersedes where they differ.

## 1. The tab bar

| Tab | Label | Symbol | Holds |
|---|---|---|---|
| 1 | **Files** | `folder` / `folder.fill` | Everything on the phone, sent or received; add and receive |
| 2 | **Sent** | `paperplane` / `paperplane.fill` | What you sent and its links |
| 3 | **Vaults** | `lock.shield` / `lock.shield.fill` | Today's home: vaults, secrets, people |
| 4 | **Lab** | `flask` / `flask.fill` | The POCs, **internal TestFlight builds only** |

- `TabView` with `.tabItem` (or the iOS 18 `Tab` API); filled symbols for the selected tab, as the system does.
- **Lab leaves the bar** before anyone but Dinis gets a build: a build flag hides the fourth tab and shows **Settings → For testers → Lab** instead. Nothing else changes.
- **Settings**: a gear (`gearshape`) at the top right of Files, Sent and Vaults, the same sheet everywhere. Not a tab.
- **Badge**: the Sent tab shows a count only for sends that need you: "Not finished" ones that can still resume. Nothing else badges (an ending link is said in its row, not on the tab).
- **State restoration**: the last tab and each tab's navigation path survive relaunch (`@SceneStorage`).
- **Something moving**: while a send or a receive runs, the In motion card (files spec 3.1) shows at the top of Files and Sent; on Vaults, nothing (it is not about files).

## 2. Files: received files live here

As files spec section 3, with the UX round's change: a file received from a link is a file like any other, with a **Received** status (`arrow.down.circle.fill`, "Received 10 Dec") on its row, and its link history on its page. **Receive a link** stays in the "+" menu. There is no Received section anywhere else.

## 3. The Sent tab

`NavigationStack`, large title **Sent**, `.searchable` ("Search sent files and names": file names and For names).

1. **In motion** (only while sending): the card from files spec 3.1.
2. **Working links**: newest first. Row as link-control spec 3 (thumbnail, For name and file name, the state in words: "Works until Thu 18 Dec · downloaded once").
3. **Not finished**: "Sending stopped at 41%, can resume" with a **Resume** button in the row (bordered, small, 44 pt target), and a Drop swipe.
4. **Ended and stopped**: collapsed to the last ten with **Show all (23)** at the end, so the tab stays short for people who send a lot.
- Swipes as built: Stop (working, stoppable), Forget (`eye.slash`).
- **Empty state**: `ContentUnavailableView` "Nothing sent yet", "Send a file from Files, and its link is kept here so you can see when it ends, or stop it.", with a **Go to Files** button.
- A job (a bundle of many files, next spec) is one row: its name ("Hale kitchen, December 2026"), "42 files · 312 MB", and the same state line.

## 4. Words

"Sent", "link", "works until", "downloaded", "stop", "forget". Never "transfer", "POC", "parts" outside Lab and Details.

## 5. Accessibility

Tab labels are words, not just symbols; the badge reads as "1 to resume". Each row one element, as in the link-control spec.
