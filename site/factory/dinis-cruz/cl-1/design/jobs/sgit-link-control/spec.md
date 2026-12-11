# SGit: link control, on the file page and in history, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 11 Dec 2026. A proposal: the lead and Dinis decide. Mock-up (light and dark, names and dates illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**From** the client panel's first pass (AgileCell__App__SGit-iOS dad553e): all three asked to see when a link ends, choose how long, and stop it now (synthesis 1); the small business called a link sent to the wrong client "the one that would actually frighten me off", and asked to know it arrived (8). **Fitted to** `LabTransfersView`, `LabTransferRecord` and `LabTransferDetail` (POC 12, LabStorageView.swift) and `LabServerAsks` on work/sgit-app-lab-7 at cc94a33. Follows the send sheet (jobs/sgit-send-sheet/), which sets the link's life and downloads.

## 1. The idea in one line

**Every link has a state you can read in words, and one obvious way to end it.**

## 2. A link's states (words, then an icon; colour only on the icon)

| State | Words | Icon |
|---|---|---|
| Working | "Works until Thu 18 Dec" (and "· 2 of 5 downloads" when limited) | `link` Accent |
| Ending soon (under 24 h) | "Ends tomorrow at 21:04" | `clock.badge.exclamationmark` Warning |
| Used up | "Used up: 5 of 5 downloads" | `link.badge.plus` secondary |
| Ended | "Ended Thu 18 Dec" | `clock` secondary |
| Stopped | "Stopped by you, 11 Dec 22:50" | `xmark.circle` secondary |
| Part way | "Part way: 41 of 100 parts · can resume until 22:10" (today's wording, without "parts" for non-lab screens: "Sending stopped at 41%") | `pause.circle` Warning |

The state is worked out from what the app stores (expiry from the send sheet, the stop time when it stops it) and, once the server reports it, downloads. Until the server reports downloads, the app never shows a guessed count.

## 3. In history (the Transfers tab; POC 12 today)

- Sections: **Working links**, **Ended and stopped**, **Received**. Newest first in each.
- Row (min 64 pt): the file's 44 pt thumbnail (or its type symbol when the file is gone), the name, and the state line from section 2. The transfer id moves to the link page's Details; it is not for a list.
- Swipe on a working link: **Stop** (destructive). On an ended or stopped one: **Forget**.
- Search by file name (and, later, by recipient when sends carry one).

## 4. On the file page

The "Sent and received" section (files spec 4.4): one row per link of this file, with its state line; tap opens the link page. A working link shows first.

## 5. The link page

Pushed from either place. Top to bottom:
1. **State header**: the icon (32 pt) and the state's words as a `.title3.weight(.semibold)` line, the date under it.
2. **The link**: in a monospaced field, middle-truncated, with **Copy** and **Share**; **Show QR code** below (today's QR, behind a tap). Hidden once the link has ended or stopped, replaced by **Send again** (a new link for the same file, through the send sheet), if the file is still on the phone.
3. **Works until** (date and time) and **Downloads** (the limit, and "1 so far" once the server reports it). **Extend by 7 days** only if the server allows it.
4. **The file**: thumbnail, name and size; tap opens the file page, or "Not on this phone any more" when deleted.
5. **Stop the link now**: a full-width destructive button. Confirmation: "Stop this link? Anyone who has it will no longer be able to open the file. This cannot be undone." Buttons **Stop the link** and Cancel. After it: the header becomes Stopped, with the time.
6. **Details** (closed `DisclosureGroup`): transfer id, sent at, size sent, SHA-256: the facts for builders and support.
7. **Forget on this phone**: a plain text button, last, with its own words.

## 6. Stop and Forget are different, and the screen says so

Today a swipe in POC 12 **forgets** a transfer, and the footer says the transfer stays on the server until it expires. A person who swipes to "get rid of" a wrong send will think the link is dead when it is not. So:
- On a working link, Forget asks first: "This link still works until Thu 18 Dec. Stop it as well?" with **Stop and forget**, **Just forget** and Cancel.
- On an ended or stopped link, Forget needs no question.

## 7. What the server already does, and what it does not (checked by the lead on dev.send.sgraph.ai, 11 Dec)

1. **Stop exists.** A transfer created with `delete_auth_hash` (the SHA-256 of a secret the app keeps in the Keychain) can be ended with `DELETE /api/transfers/delete/{id}` and the secret in `x-sgraph-transfer-delete-auth`; downloads then answer 404. So **Stop the link now** is real for links sent from the next build on. Links sent before carry no secret and cannot be stopped: their page shows the button disabled with "Not for this link: it was sent before links could be stopped", and Forget explains that the link keeps working until it ends.
2. **Counts exist.** `GET /api/transfers/info/{id}` gives `download_count`, `max_downloads`, `expires_at` and `is_expired`, with no who or where. Show "2 of 5 downloads" (or "Opened twice" with no limit) to the sender only. Read it when the link page opens and when history is pulled to refresh, not on a timer. If the uploader's own check after sending counts as a download, subtract it (the family's second pass saw 1 before anyone opened the link).
3. **Extend does not exist.** Hide **Extend by 7 days** until a route exists (an ask for `LabServerAsks`); "Send again" covers the need meanwhile.
4. **Used up** and **Ended** come from `download_count >= max_downloads` and `is_expired`; **Stopped** from the app's own record of its DELETE (the server answers 404 either way, so the app keeps the reason).

## 8. Accessibility

Each row one element: "holiday-video.mov, link works until Thursday 18 December, 2 of 5 downloads." The Stop button and the swipe action carry the same label. State colours never carry the meaning alone. 44 pt targets throughout.
