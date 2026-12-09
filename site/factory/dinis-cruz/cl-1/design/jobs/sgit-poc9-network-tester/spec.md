# SGit large file lab, POC 9: network tester, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 9 Dec 2026. A proposal: the lead and Dinis decide. **The reference**: implemented on voicedebrief/VoiceDebrief__App__iOS work/sgit-app-lab-6 (3842d66); review against it: [review-3842d66.md](review-3842d66.md). An earlier refit to v0.1.157 is superseded: [spec-refit.md](spec-refit.md). Mock-up (light and dark, figures illustrative): [index.html](index.html).

Scope: one SwiftUI screen, `LabSpeedTest`, Swift Charts only, iPhone portrait first (390 pt wide; works from 320 pt to iPad), light and dark, Dynamic Type and VoiceOver.

## 1. What the screen answers

Three questions, in this order, one card each:
1. **Where does a request's time go?** Handshake: DNS, TCP, TLS, send, wait, receive.
2. **Does splitting an upload help?** One part against four in parallel, in Mbit/s.
3. **Does splitting a download help?** Whole file against four byte ranges, in Mbit/s.

## 2. Layout (top to bottom, one ScrollView)

`NavigationStack`, title "Network tester" (`.inline`), toolbar: a `ShareLink` (export JSON of the last run) and an info button (what is sent, see 2.1).

Background `Color(.systemGroupedBackground)`; each card a `VStack(alignment: .leading, spacing: 12)` with 16 pt padding, `Color(.secondarySystemGroupedBackground)`, corner radius 12 (continuous), 16 pt side margins, 16 pt between cards. Card heading: `.headline`; one-line caption under it in `.footnote`, `.secondary`.

### 2.1 Setup card
- Endpoint: host name only, `.subheadline.monospaced()`, `.secondary`, one line, truncating in the middle.
- **File size**: segmented `Picker` 5, 10, 20 MiB (one size per run), or "All" to run the three in turn.
- **Repeats**: `Stepper` 1 to 5 (default 3). Charts show the median as the bar and each repeat as a dot.
- **Run test**: full-width `.borderedProminent`, `.controlSize(.large)`. While running it becomes "Stop" (`.bordered`, `.red` tint) and the card shows one status line: `ProgressView(value:)` plus a step label such as "Upload, 10 MiB, 4 parts: part 3 of 4" (`.footnote.monospacedDigit()`).
- Footnote: "Test files are random bytes, encrypted on this phone before upload. Nothing from your vaults is sent." (state only what the code does; adjust if it differs).

### 2.2 Handshake card
- Heading "Handshake", caption "Time to first byte and where it goes, per request".
- **Chart: a waterfall**, one row per request (Cold, then Reused 1, Reused 2 ...). Each phase is a `BarMark(xStart:xEnd:y:height: .fixed(14))` placed at its real offset from the request's `fetchStartDate`, so gaps show. `.foregroundStyle(by: .value("Phase", phase.title))` with the scale in section 4. Corner radius 3 via `.clipShape`. 2 pt gap between segments comes for free if each segment is drawn 1 pt short at each end (or a 1 pt surface `stroke`).
- Total in ms as a trailing `annotation(position: .trailing)` on the last segment, `.caption.monospacedDigit()`, `.secondary`.
- x axis: ms, 3 to 4 ticks, `AxisGridLine` at 0.5 opacity of `.secondary`; y axis labels leading, `.caption`.
- Height: rows × 28 pt + 28 pt axis; min 120 pt.
- Legend under the chart, in pipeline order, two rows of three on a phone: swatch 10 × 10 rounded 2, label `.caption`. Reused-connection rows have no DNS, TCP, TLS; say so in the caption under the chart: "Reused: the connection was already open (no DNS, TCP or TLS)."
- Under the legend, a three-column summary row of medians: **Setup** (DNS+TCP+TLS), **Wait** (server), **Receive**, each `.title3.bold().monospacedDigit()` with a `.caption` label.
- Tap a row: a sheet with the table view (phase, start, duration ms), the protocol (`networkProtocolName`, for example h2 or h3), `isReusedConnection`, and the TLS version if shown by the metrics. This table is also the accessible view of the chart.

### 2.3 Upload card
- Heading "Upload", caption "One part against four in parallel".
- **Hero comparison**: two stat tiles side by side (`Grid`, equal width): "1 part" and "4 in parallel", each the median Mbit/s for the selected size, `.title.bold().monospacedDigit()`, a 10 pt swatch in its series colour before the label. Under them one sentence in text colour: "4 in parallel was 1.8× faster" or "... 0.9×, slower" (never colour alone for better or worse).
- **Chart A, throughput by size** (shown when "All" sizes ran, or once more than one size has results): grouped `BarMark(x: .value("Size", "10 MiB"), y: .value("Mbit/s", median))`, `.foregroundStyle(by: .value("Mode", mode))`, `.position(by: .value("Mode", mode))`, bar width ratio 0.7, radius 4 at the top only. Each repeat a `PointMark` (symbol size 30, `.secondary` fill with a 2 pt surface ring) over its bar. Value label above each bar, `.caption2.monospacedDigit()`. y from 0, axis "Mbit/s".
- **Chart B, where the time went for 4 parts**: lanes over time, one row per part plus a "1 part" row on the same seconds axis: `BarMark(xStart: start, xEnd: end, y: .value("Part", "Part 2"))`. Parts in the series 2 colour, the 1 part row in series 1. This shows overlap and the slowest part (which sets the wall time). Height 5 rows × 24 pt.

### 2.4 Download card
Same as 2.3 with "Whole file" and "4 ranges" (series 1 and 2), and Chart B rows "Range 1 to 4".

### 2.5 States
- **Before first run**: each result card shows its heading and a `ContentUnavailableView` ("No results yet", "Run a test to measure this network") at 120 pt; no empty axes.
- **Running**: cards fill in as each step finishes; the step in progress shows a small `ProgressView()` in its card heading.
- **Error**: inline row in the card that failed, `exclamationmark.triangle.fill` + text ("TLS failed after 3.1 s: the server closed the connection"), plus "Try again". Status colours only with icon and words.
- **Stopped**: what finished stays; a footnote "Stopped by you at upload, part 2 of 4".

## 3. Numbers (define once, show consistently)

- Phases from the last `URLSessionTaskTransactionMetrics` of each task: DNS = domainLookupStart..End; TCP = connectStart..secureConnectionStart (or connectEnd when there is no TLS); TLS = secureConnectionStart..End; Send = requestStart..requestEnd; Wait = requestEnd..responseStart; Receive = responseStart..responseEnd. A nil pair means the phase did not happen (reused); draw nothing.
- Mbit/s = bytes × 8 / seconds / 1 000 000. Upload bytes = `countOfRequestBodyBytesSent`; download bytes = `countOfResponseBodyBytesReceived`.
- Seconds: **wall time from fetchStart to responseEnd**, the same way for both modes. For one part, that task's fetchStart..responseEnd; for four in parallel, the earliest fetchStart to the latest responseEnd across the four, never the sum or average of the parts. (Corrected 9 Dec: the first version timed one part from requestStart, which leaves out its connection set-up while the four parallel parts include theirs, flattering the single part.)
- Sizes in MiB (1 MiB = 1 048 576 bytes); speeds in Mbit/s (decimal). Label both units every time.
- Median of repeats for bars and tiles; every repeat drawn as a dot. Speeds 1 decimal below 100, none above; ms whole numbers.

## 4. Colour

Text never wears a series colour: values, labels and legends use `.primary` and `.secondary`.

**Accent:** iOS system blue fails 4.5:1 for text on grouped backgrounds (3.6:1 on #f2f2f7) and for white on a filled button (4.0:1 light, 3.6:1 dark). Set the app's AccentColor asset to #0060DF (light) and #4DA3FF (dark) for tinted text, and fill the Run button with #0060DF in both modes (white label, 5.6:1).

Define the series colours as colour assets with Any and Dark appearances (validated with the design team's palette checker: adjacent pairs pass colour-vision checks in both modes; four light steps are below 3:1 against white, so the legend, direct labels and the table view are required, not optional).

| Asset | Use | Light | Dark |
|---|---|---|---|
| PhaseDNS | DNS | #257de0 | #338ced |
| PhaseTCP | TCP | #f47230 | #e76624 |
| PhaseTLS | TLS | #00b894 | #00a888 |
| PhaseSend | Send | #f2a600 | #d28e05 |
| PhaseWait | Wait | #ee7fac | #e24d8b |
| PhaseReceive | Receive | #008a17 | #0aac23 |
| SeriesOne | 1 part, whole file | #257de0 | #338ced |
| SeriesFour | 4 parallel, 4 ranges | #f47230 | #e76624 |

`.chartForegroundStyleScale(domain: Phase.allCases.map(\.title), range: Phase.allCases.map(\.color))` with the domain in pipeline order, fixed, so a reused row (no DNS, TCP, TLS) never repaints the others. Same for Mode.

## 5. Accessibility

- Every chart gets `.accessibilityChartDescriptor` (Audio Graphs) and a plain `.accessibilityLabel` summary, for example "Cold request 281 milliseconds: DNS 28, TCP 34, TLS 69, send 2, wait 129, receive 19".
- Dynamic Type: tiles wrap to one column at accessibility sizes (`ViewThatFits`); chart labels use `.caption` and grow; charts keep their height per row.
- Minimum 44 pt tap targets (rows, buttons). Respect Reduce Motion (no animated bar growth when on).

## 6. Not in this POC
History across launches, server choice, background runs, cellular against Wi-Fi labels (could come from `NWPathMonitor` later).
