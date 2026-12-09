# SGit Vaults home: the "Large file lab" row, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 9 Dec 2026. A proposal: the lead and Dinis decide. Mock-up (light and dark, figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Fitted to** the third section of `VaultsView` (Apps/SGit/Sources/UI/VaultsView.swift) and `SGSectionRow` / `SGSection` (UI/Design/Sections.swift), voicedebrief/VoiceDebrief__App__iOS work/sgit-app-lab-6 at 3842d66.

## 1. The problem

The lab row is the only row in its section that is not an `SGSectionRow`: no thumbnail, a regular-weight title, a `.subheadline` line where its siblings use `.footnote`. It looks like a leftover, and it says nothing about what the lab is doing: a 500 MiB upload can be running in the lab while the home screen looks idle.

## 2. The row

1. **Make it a section like its siblings.** Add `case lab` to `SGSection`: title "Large file lab", symbol `flask`, line "Send large files, encrypted; test the network". Draw it with `SGSectionRow`, so title weight, icon, spacing and the accessibility-size behaviour (thumbnail goes, words wrap) match Gallery and Sign-ins.
2. **Its thumbnail is live, not a picture.** In place of `Image(section.art)`, a `LabThumb` (72 × 54, same corner radius `DS.Radius.control`, `Color(.tertiarySystemFill)` background): a 6 × 4 grid of 9 pt squares, 3 pt apart, centred. It is the parts grid in miniature, with the POC 2 colours (Good, Warning, Serious, Critical by attempts; waiting striped; to do as track).
   - While a transfer runs: the parts are bucketed into 24 cells in order; each cell shows its bucket's share sent as a bottom-up fill, in the colour of the most attempts in that bucket. Updated by the same 1 s `TimelineView`.
   - Otherwise: the last transfer's final state, or, before any transfer, a fixed pattern (16 Good, 8 track) so the row never shows an empty box.
   - `accessibilityHidden(true)`, as the other thumbnails; the line below says it in words.
3. **Its line says what is happening**, first match wins, `.footnote`:
   - **Running**: "Sending holiday-video.mov · 62%" (or "Receiving ..."), then a 3 pt `ProgressView(value: fraction)` under the line, tinted AccentColor. If parts wait: "· 2 waiting" with `pause.circle.fill` in Critical before it.
   - **Stopped or failed** (this launch): `exclamationmark.triangle.fill` in Critical, "Upload stopped at 62%: tap to see why".
   - **Finished** (this launch): `checkmark.circle.fill` in Good, "Sent holiday-video.mov, 500 MiB in 4:12".
   - **A network test ran** (this launch, nothing above): "Last test: 72.8 Mbit/s up, 121.9 down (10 MiB, 4 in parallel)".
   - **Otherwise**: the static line.
   Words carry the meaning; icons and colours only repeat it. Numbers `.monospacedDigit()`.
4. **Data**: read `LabUploadRun.shared`, `LabDownloadRun.shared` (through `LabTransferShowing`: `headline`, `fraction`, `waitingParts`, `parts`) and `LabSpeedRun.shared.samples`, all already observable. No new storage; "this launch" keeps it simple (a stored summary for after a relaunch can come later).
5. **VoiceOver**: the row stays one element: "Large file lab. Sending holiday-video.mov, 62 percent, 2 parts waiting." `accessibilityValue` carries the percentage while running.
6. **Footer**: unchanged.

## 3. Not in scope
A home-screen widget or Live Activity for long transfers (a natural next step: the same 24-cell thumbnail fits a Live Activity's compact view).
