# SGit large file lab, POC 9: refit to v0.1.157 (superseded)

**Superseded.** The lead implemented the first spec ([spec.md](spec.md)) and moved the code to it (work/sgit-app-lab-6, 3842d66), and asked to keep spec.md as the reference. Kept for the record only.

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 9 Dec 2026. A proposal: the lead and Dinis decide. Mock-up (light and dark, figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Fitted to the code** in voicedebrief/VoiceDebrief__App__iOS, dev at bfd8650 (v0.1.157): `LabSpeedView` and `LabSpeedRun` in Apps/SGit/Sources/Lab/LabSpeedTest.swift, `LabTiming` in LabNetwork.swift. Names below are the code's. Swift Charts only, Apple SDK only. iPhone portrait first (390 pt; works from 320 pt), light and dark, Dynamic Type, VoiceOver.

## 1. What the screen answers

1. **Where does a request's time go?** Handshakes: DNS, TCP, TLS, send, wait, receive.
2. **Does splitting an upload help?** 1 part (5 MiB), 4 parts one at a time (20 MiB), 4 parts in parallel (20 MiB).
3. **Does splitting a download help?** The 20 MiB file whole, against 4 ranges in parallel.
4. **Is it our path or the phone's connection?** M-Lab, opt in, as a reference line.

## 2. Two findings in today's view (fix first, they change what Dinis reads)

1. **One chart mixes handshakes with transfers.** "Where the time goes" plots every `LabTiming` (5 handshakes of about 100 to 300 ms, 9 upload parts and 5 download requests of seconds each) on one ms axis, so the handshakes collapse to slivers. Split it by `kind`: handshakes in their own section; upload parts and download ranges inside their own sections (2.3, 2.4 below).
2. **Phase colours come from the default palette.** `.chartForegroundStyleScale(domain: Self.phases)` sets the order but not the colours. Pass `range:` too (section 4), so the colours are fixed and validated, and a reused row (no DNS, TCP, TLS) never repaints the others.

## 3. Layout: keep the `List`, one Section per question

Keep `List` (inset grouped) and its sections; the change is in the content of each.

### 3.1 Test (first section)
- Idle: one full-width **Run every test** button (`.borderedProminent`, `.controlSize(.large)`, `speedometer` icon) as the section's first row; under it one row of three `.bordered` small buttons: **Handshakes**, **Uploads**, **Downloads**. Downloads is disabled until an upload test has run, with "Downloads reuse the last 20 MiB upload" as its footnote, rather than "(after an upload test)" in the label.
- Running: `run.step` with a `ProgressView()` leading, `.footnote.monospacedDigit()`, and **Stop** (`role: .destructive`). Optional later: a determinate `ProgressView(value:)` if `LabSpeedRun` exposes a step count (it does not today).
- `run.problem`: `Label(problem, systemImage: "exclamationmark.triangle.fill")`, red tint on the icon, the text in `.primary` (red text on grouped background is hard to read).
- Keep the footer as is (what is sent, where, expiry, mobile data). It is accurate to the code.

### 3.2 Handshakes
- Header "Handshakes", footer "New: a fresh connection each time. Reused: the connection was already open, so no DNS, TCP or TLS."
- Chart: `run.timings.filter { $0.kind == "handshake" }`, one row each, labelled from `name` as **New 1, New 2, New 3, Reused 4, Reused 5**. Phases stacked in order with `BarMark(x: .value("ms", ms), y: .value("Request", label), height: .fixed(14))`. A 1 pt surface-coloured stroke on each segment gives the 2 pt gap between phases; corner radius 3.
- Total `totalMs` as a trailing annotation, `.caption.monospacedDigit()`, `.secondary`. Note: the bar's stacked sum can be shorter than `totalMs` (the task interval includes time between phases); show `totalMs` as the label and let the bar end where the phases end.
- Legend below in pipeline order, two rows of three: swatch 10 × 10 (radius 2), label `.caption`. Capitalise: DNS, TCP, TLS, Send, Wait, Receive.
- Summary row under the chart, medians of the three new connections: **Setup** (DNS + TCP + TLS), **Wait**, **Receive**, each `.title3.bold().monospacedDigit()` over a `.caption` label. One line under it: protocol and reuse from `proto` ("h2, 3 new and 2 reused connections").
- Height: rows × 28 + 30 pt.
- Tap a row: a sheet with the table of `LabTiming` fields (the accessible view of the chart) and `line` from the log.

### 3.3 Uploads
- Header "Uploads", footer "Each part is 5 MiB of encrypted random bytes. Speed is the whole upload's bytes over its wall time."
- **Three stat tiles** (`Grid`, three equal columns; at accessibility sizes `ViewThatFits` falls back to one column): **1 part** (5 MiB), **4 one at a time** (20 MiB), **4 in parallel** (20 MiB). Each: 10 pt swatch and label `.caption`, the `Result.mbps` value `.title2.bold().monospacedDigit()`, "Mbit/s" `.caption2`.
- **Verdict sentence**, text colour, comparing the two 20 MiB runs only (the fair pair): "4 in parallel was 1.9× faster than one at a time." Or "... 0.9×, slower". The 5 MiB single part is not size matched; say so once in the footer if it is compared.
- **Chart A, speed by mode**: horizontal `BarMark(x: .value("Mbit/s", mbps), y: .value("Mode", label))`, colour by mode (section 4), value as trailing annotation. If M-Lab has run, a dashed `RuleMark(x: .value("M-Lab", mlabUpload))` labelled "M-Lab upload" at the top (`.secondary`, dash [4, 3]).
- **Chart B, the parts**: the 9 upload `LabTiming`s, grouped by mode, each stacked Send, Wait, Receive (DNS, TCP, TLS appear only when a part opened a new connection). Labels "Part 1" to "Part 4" under a small mode heading. This shows a slow part at a glance. When `LabTiming` gains a start offset (suggested: `startMs`, from `metrics.taskInterval.start` against the run's clock), switch the parallel group to lanes on a shared seconds axis (`BarMark(xStart:xEnd:y:)`), which shows the overlap and that the slowest part sets the wall time.

### 3.4 Downloads
Same shape as 3.3 with two tiles, **Whole** and **4 ranges** (20 MiB each), the verdict "4 ranges was 1.4× faster", Chart A with the M-Lab download line, and Chart B with the whole request and ranges 1 to 4.

### 3.5 M-Lab (opt in, every time)
Keep the copy and the consent toggle exactly: they are clear and honest. Place this section after Downloads (it is the reference, not the main test). After a run, show two figures in the section, **M-Lab download** and **M-Lab upload** (Mbit/s), plus "Smallest round trip 14 ms" when logged, and draw them as the reference lines in 3.3 and 3.4. Results with `kind == "m-lab"` stay out of the upload and download tiles.

### 3.6 Latest
Keep as is (last six lines and the whole log). Add a `ShareLink` in the toolbar exporting `telemetry()` as `poc9-last-test.json`.

### 3.7 States
- Before the first run: each result section shows a one-line `.secondary` placeholder ("Run the handshakes to see where the time goes"); no empty axes.
- Running: sections fill in as each result arrives (they already do).
- Stopped or failed: what finished stays; the problem line says which step.

## 4. Colour

Text never wears a series colour: values, labels and legends use `.primary` and `.secondary`. Colour assets with Any and Dark appearances; checked with the design team's palette validator (adjacent pairs pass colour-vision checks in both modes; four light steps sit below 3:1 against white, so legends, value labels and the table sheet are required).

| Asset | Use | Light | Dark |
|---|---|---|---|
| PhaseDNS | DNS | #257de0 | #338ced |
| PhaseTCP | TCP | #f47230 | #e76624 |
| PhaseTLS | TLS | #00b894 | #00a888 |
| PhaseSend | Send | #f2a600 | #d28e05 |
| PhaseWait | Wait | #ee7fac | #e24d8b |
| PhaseReceive | Receive | #008a17 | #0aac23 |
| ModeSingle | 1 part; whole download | #257de0 | #338ced |
| ModeParallel | 4 in parallel; 4 ranges | #f47230 | #e76624 |
| ModeSerial | 4 one at a time | #00b894 | #00a888 |

The three mode colours are the palette's first three, which pass in every pair, not just adjacent ones. Parallel is orange in both uploads and downloads, so "split" reads the same everywhere.

**Accent:** iOS system blue fails 4.5:1 for text on the grouped background (3.6:1 on #f2f2f7) and for white on a filled button (4.0:1 light, 3.6:1 dark). Set AccentColor to #0060DF (light) and #4DA3FF (dark); fill Run every test with #0060DF in both modes (white label, 5.6:1).

## 5. Numbers (as the code computes them; show them consistently)

- Phases (`LabTiming.from`): last transaction metrics; DNS = domainLookupStart..End; TCP = connectStart..(secureConnectionStart or connectEnd); TLS = secureConnectionStart..End; Send = requestStart..End; Wait = requestEnd..responseStart; Receive = responseStart..End. Missing dates give 0: draw nothing for a 0 phase.
- Speed tiles use `Result.mbps`: bytes × 8 / wall seconds / 1 000 000, with wall time from before the first part to after the last (already so in `uploads` and `downloads`). Never add or average the parts' own speeds.
- Sizes in MiB, speeds in Mbit/s (decimal): label both units every time. One decimal below 100 Mbit/s, none above; ms as whole numbers.

## 6. Accessibility

- `.accessibilityChartDescriptor` on each chart, and an `.accessibilityLabel` summary, for example "New 1, 281 milliseconds: DNS 28, TCP 34, TLS 69, send 2, wait 129, receive 19".
- Tiles reflow to one column at accessibility sizes; chart text uses `.caption` and grows.
- Tap targets at least 44 pt. Respect Reduce Motion.

## 7. Not in this POC
Choosing a file size or repeats (the code runs fixed sizes once; adding repeats would let the charts show spread as dots), history across launches, Wi-Fi or cellular labels (`NWPathMonitor`).
