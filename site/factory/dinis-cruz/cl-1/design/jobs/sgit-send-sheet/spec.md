# SGit: the send sheet, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 11 Dec 2026. A proposal: the lead and Dinis decide. Mock-up (light and dark, names and figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**From** the client panel's first pass (AgileCell__App__SGit-iOS dev dad553e, research/2026-12-11__panel-first-pass-synthesis.md and the three reports under research/clients/): all three asked for a plain send with one button and server, part size and parts in flight hidden (synthesis 2); two asked for size, time and data up front with a smaller copy offered (5); all three asked to choose how long the link lasts (1); the journalist asked that the file name stay off the Lock Screen and that location be stripped (9). **Fitted to** `LabSendView` (POC 2), `LabUploadRun` (7-day expiry and `max_downloads: 0` at lines 616 to 619; the Lock Screen title "Sending \(fileName)" at 312), `LabMediaView` (POC 5 presets) and `LabNetworkPolicy` (POC 7) on work/sgit-app-lab-7 at cc94a33.

## 1. The idea in one line

**Say what will happen, then one button.** Everything a person needs to decide (how big, how long, which network, how long the link lives) is on the sheet in words; everything a builder tunes is behind Advanced.

## 2. Where it opens

From **Send encrypted** on the file page, the leading swipe and the context menu: a sheet (`.presentationDetents([.medium, .large])`, `.large` when a smaller copy is offered), not a pushed screen. POC 2 stays in the lab for builders, with everything shown.

## 3. The sheet, top to bottom

**3.1 Header.** 44 pt thumbnail, the file's name (middle truncation), and its size and length: "IMG_4821.MOV · 2.0 GB · 3:42". Trailing: Cancel.

**3.2 What will happen** (one grouped card, three lines, each an SF Symbol and words; numbers monospaced):
- `wifi` "On Wi-Fi: about **25 minutes**" or `antenna.radiowaves.left.and.right` "On mobile data: uses about **2.0 GB**". The time comes from this phone's last finished upload on the same kind of network (average Mbit/s kept per network kind); with none, say "Time depends on your connection" and let the dashboard give "left" once it moves. Never a time from nothing.
- `lock` "You can lock the phone: it keeps sending" (when continued processing is granted; else "Keep the app open while it sends").
- `clock.badge.exclamationmark` only when the estimate passes 45 minutes: "If it stops for more than an hour, it starts again. Stay on Wi-Fi and plugged in." (the part-address hour, until the server can sign them again). Words in `.primary`, the icon in Warning.

**3.3 Send a smaller copy?** Shown when the estimate passes 10 minutes, on mobile data, or above 500 MB; otherwise absent. A segmented choice, each with its own size and time under it, from `AVAssetExportSession`'s output-length estimate (`estimatedOutputFileLengthInBytes`) and the same speed:
- **Original** 2.0 GB, 25 min · **1080p** 610 MB, 8 min · **720p** 310 MB, 4 min · **Sound** 6 MB.
- "About" in front of every figure. The chosen copy is made, then sent, as one job with one bar ("Making a smaller copy, then sending"). The copy must be made under a background task (the journalist found POC 5's export runs only while the screen is on), or the sheet says "Keep the app open while the copy is made".
- Trim is not here: it is on the file page; one decision at a time.

**3.4 On mobile data** (only when the phone is on it): a two-way choice, **Send now** or **Wait for Wi-Fi**, defaulting to the POC 7 rule. This is per send, which is what the journalist asked for; the global rule stays in Settings as the default.

**3.5 The link** (grouped card):
- **Works for**: segmented **1 day**, **7 days**, **30 days** (default 7, today's value), with the end date in words under it: "Until Thursday 18 December".
- **Downloads**: menu **Unlimited** (default, `max_downloads: 0` today), **1**, **5**, **10**.
- Only values the server accepts; if 30 days is beyond its limit, offer what it allows.

**3.6 Privacy** (photos and videos only): toggle **Remove location and camera details**, on by default for photos; for videos on when a smaller copy is made (the export can drop them) and shown as "Kept" with a short reason when sending the original untouched. Lock Screen: the continued-processing title becomes "Sending a file" (not the file's name), always.

**3.7 Advanced** (`DisclosureGroup`, closed): Server, Part size, Parts in flight, Keep the screen on. The access key is not here: it is set once in Settings, and the sheet says "Add your access key in Settings to send" with a button there when it is missing, instead of the Send button.

**3.8 The button**, pinned at the bottom (`safeAreaInset(edge: .bottom)`), full width, `.borderedProminent`, 50 pt: it names what it does, **Send 2.0 GB** or **Send smaller copy · 310 MB** or **Send on Wi-Fi · 2.0 GB** (when waiting). Under it, `.footnote`, `.secondary`: "Encrypted on this phone. The server never sees the file."

**3.9 Your name and a note** (12 Dec, from the bundle format: every send carries a card, a single file being a bundle of one): **Your name** read-only from Settings ("Set your name" when empty) and an optional **Note**, both sealed in the card for the recipient's page.

## 4. After Send

The sheet closes; the file's row and the In motion card show progress (files spec 3.1). When it finishes, a **Sent** sheet (medium):
- `checkmark.circle.fill` (Good) "Sent", the name and size.
- The link in a field with **Copy** and **Share** (`ShareLink`), the QR code (collapsed behind "Show QR code").
- "Works until Thursday 18 December · unlimited downloads" and **Stop the link now** (destructive, confirmed), real through SG/Send's delete route with the secret kept in the Keychain (link-control spec section 7).

## 5. Words (from the panel's glossary, small-business report)

Never on this sheet: transfer, part, ETag, ciphertext, server (outside Advanced), parts in flight, URL. Use: link, file, copy, send, works until, downloads.

## 6. Accessibility

Each line of 3.2 one element. Segmented choices read with their size and time ("720p, about 310 megabytes, about 4 minutes"). The pinned button stays above the keyboard and at least 50 pt. Dynamic Type: the smaller-copy choice becomes a list of four rows at accessibility sizes.

## 7. Not in this sheet (next jobs)
Many files in one send (needs the bundle or vault decision), a note and sender name for the recipient (needs the recipient page, job 3), opened and downloaded signals (needs the server).
