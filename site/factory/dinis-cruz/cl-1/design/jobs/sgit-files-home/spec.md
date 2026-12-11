# SGit: your files as the home of the app, and the file page, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 11 Dec 2026. A proposal: the lead and Dinis decide; the UX researcher and synthetic clients asked for through cl-1.maestro will test it. Mock-up (light and dark, names and figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**The brief** (Dinis, 11 Dec, after testing v0.1.166, relayed by the lead): the lab's file list becomes the start of a file manager and editor, the first screen of a full file-sharing app: (a) a progress bar while a file copies in; (b) tap a file to see it, with preview, details and analysis, and rename, trim, send encrypted, delete; (c) the home of the app becomes your files, with sending, receiving and history around them.

**Read from** voicedebrief/VoiceDebrief__App__iOS dev at c12c671: `LabIntakeView` (POC 1), `LabPhoneView` (POC 11), `LabTransfersView` and `LabTransferRecord` (POC 12), `LabHome`.

## 1. The idea in one line

**Files first, movement around them.** The first screen is what you have; anything moving (coming in, going out) floats above it; what happened before is one tab away. The lab stays, for the people building it.

## 2. Structure (decision for Dinis: the tab bar)

A `TabView` with four tabs, Files first:

| Tab | Symbol | What it holds | From |
|---|---|---|---|
| **Files** | `folder` | Every file in the app, newest first; add and receive | POC 1, 11 |
| **Transfers** | `arrow.up.arrow.down` | Sending and receiving now, then everything sent and received | POC 2, 10, 12 |
| **Vaults** | `lock.shield` | Today's home (vaults, secrets, people) | VaultsView |
| **Lab** | `flask` | The POCs, as today | LabHome |

If Dinis wants Vaults to stay the home for now, Files becomes the first row of VaultsView instead and nothing else in this spec changes.

## 3. Files (the home)

`NavigationStack`, large title **Files**, `.searchable` (by name; later by type).

**Toolbar:** trailing **+** `Menu`: *From Photos*, *From Files*, *Receive a link* (POC 10: paste, type or scan), *Scan a QR code*. Leading: **Select** (multi-select for send or delete). Settings stays in Vaults.

**3.1 In motion** (only when something is moving; otherwise absent, no empty box). One compact card per copy or transfer, above the list, inside the first `Section`:
- 40 × 30 mini parts thumbnail (the lab row's `LabThumb`, scaled) for transfers; the file's own thumbnail for copies.
- Line 1: verb and name, "Sending holiday-video.mov", middle truncation, `.subheadline.weight(.semibold)`.
- Line 2: `ProgressView(value:)` 4 pt, then "62% · 312 MiB of 500 MiB · 0:31 left", `.caption.monospacedDigit()`, `.secondary`. Waiting parts: `pause.circle.fill` in Critical plus "2 waiting".
- Tap: the POC 2 or POC 10 dashboard. Swipe: Pause / Stop.

**3.2 Copying in (brief item a).** The file appears in the list **at once** as a row in a copying state, not as a "Copying 9.0 s" line elsewhere:
- *From Files*: determinate bar from bytes copied over the known total, "Copying 41% · 1.2 GB".
- *From Photos*: Photos often gives no total until it is done. Use the `Progress` that `PhotosPickerItem.loadTransferable(type:completionHandler:)` returns (its `fractionCompleted` moves when Photos reports, for example while downloading an iCloud original; check on device). If it does not move, show an indeterminate bar with the stage in words: "Getting the original from Photos" then "Copying" then "Checking (SHA-256)", with elapsed time. Never a bar that jumps from 0 to 100.
- After the copy, **Checking** (the SHA-256) gets its own determinate bar if the hasher reports bytes read; it takes seconds on large files and deserves to be seen.
- Cancel: swipe or the row's context menu.

**3.3 The list.** `List` (inset grouped), sections by date added: **Today**, **This week**, **Earlier**. Row (min 64 pt):
- Thumbnail 56 × 56, radius 8: the video's poster frame (`AVAssetImageGenerator`) with its duration in a bottom-right capsule ("4:12", white on black 60 %); images their own thumbnail; others the type's symbol on `tertiarySystemFill`.
- Name, `.body`, one line, middle truncation (keeps the extension).
- Meta, `.footnote.monospacedDigit()`, `.secondary`: "1.2 GB · 4K · 60 fps" for video, "4.1 MB · 4032 × 3024" for photos, size alone otherwise.
- Status, trailing, only when there is one: `paperplane.fill` "Sent" (sent at least once), `arrow.down.circle.fill` "Received", or "Copying 41%" during intake. Words beside icons; text colour, icons in Accent.
- Swipe leading: **Send** (Accent). Swipe trailing: **Delete** (destructive, confirmation as 4.5).
- Context menu (long press): Send encrypted, Trim, Rename, Share, Save to Photos, Delete. With a preview of the thumbnail.
- Footer: "1.8 GB used by 6 files · 41.2 GB free" (from POC 11).

**Empty state:** `ContentUnavailableView` "No files yet", "Bring a video or a photo in from Photos or Files, or receive one from a link.", with two buttons: **From Photos**, **Receive a link**.

## 4. The file page (brief item b)

Pushed from the row. `.navigationTitle(name)`, `.inline`. Toolbar: `ShareLink` and a `Menu` (Rename, Save to Photos, Show in POC 11, Delete).

**4.1 Preview**, full width, 16:9 (images keep their ratio, up to 4:5), radius 12: `VideoPlayer` for video (paused, poster shown, system controls), a zoomable image for photos, a waveform with play for sound, `QLThumbnail` otherwise.

**4.2 Title row**: the name, `.title3.weight(.semibold)`, two lines; under it the meta line as in the list. **Rename** is a tap on the name (an inline `TextField`, the extension kept and shown greyed), not only a menu item.

**4.3 Actions**, one row under the title:
- **Send encrypted**: `.borderedProminent`, full width on its own row, `lock.fill` icon. Opens POC 2 with this file chosen.
- Then three equal `.bordered` buttons with icon over label: **Trim** (`scissors`, opens POC 5 with this file), **Smaller** (`arrow.down.right.and.arrow.up.left`, POC 5's 1080p to 480p or sound only), **Transcript** (`text.quote`, POC 6), each only for files they apply to.

**4.4 Sent and received** (only when there is history): this file's transfers, matched by SHA-256 across `LabTransferRecord`: "Sent 11 Dec, 21:04 · link", "Received 10 Dec from a link". Tap: the transfer's page with link and QR (POC 12).

**4.5 Details** (`Section`, `LabValue` rows, values monospaced digits):
- *File*: Size (bytes in full on tap: "1,288,490,188 bytes"), Type, Added (date, time and source: "from Photos, original"), Created (from the file's metadata, if present).
- *Video* (when it is one): Duration, Resolution ("3840 × 2160, 4K"), Frame rate, Video codec ("HEVC, 10-bit HDR" when known), Audio ("AAC, 48 kHz, stereo"), Bit rate ("38.4 Mbit/s", overall).
- *Photo*: Dimensions, Camera and lens when present, Location only behind a tap ("Show location"), never in a thumbnail or share.
- *Integrity*: SHA-256 in `.caption.monospaced()`, middle-truncated on one line with **Copy** and **Show all**; and "Checked on the phone when it came in" with the date.

**4.6 Delete**, last, `role: .destructive`. Confirmation dialog: "Delete holiday-video.mov from this phone? Copies you sent stay on the server until their links expire." Buttons: **Delete** and Cancel.

## 5. Transfers tab (outline; detail in a later job)

Top: **Now** (the same in-motion cards as 3.1, with the full dashboard one tap away). Then **History** by date, each row: direction icon and word, name, size, status ("Sent", "Part way: 41 of 100 parts, can resume", "Received"), and the link with QR on tap (POC 12). A **Receive a link** button at the top for POC 10.

## 6. Colour, type, motion

System colours and the app's AccentColor (#0060DF light, #4DA3FF dark); status colours only for transfer state (Good, Critical), always with words. SF Pro throughout; numbers `.monospacedDigit()`. Progress animates linearly per update; Reduce Motion: no pulsing, bars jump. Light and dark from system colours; thumbnails get a 0.5 pt `.separator` border so dark posters do not melt into dark mode.

## 7. Accessibility

Each row one element: "holiday-video.mov, 1.2 gigabytes, 4 minutes 12 seconds, 4K, sent." Copying rows expose progress as `accessibilityValue`. Swipe actions also in the rotor (`accessibilityActions`). Every button 44 pt. Dynamic Type: thumbnails scale to 72 pt at accessibility sizes, meta wraps.

## 8. For the review of (a) and (b) now being built

I will review the lead's plain-iOS build against sections 3.2, 3.3 and 4 when it lands; the plain style (List rows with a thumbnail, a Form-style file page, swipe to delete, context menu) is the right base, and nothing here needs it thrown away.
