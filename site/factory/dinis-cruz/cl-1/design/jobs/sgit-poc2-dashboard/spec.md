# SGit large file lab, POC 2: transfer dashboard and parts grid, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 9 Dec 2026. A proposal: the lead and Dinis decide. Mock-up (light and dark, figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Fitted to** `LabTransferDashboard`, `LabPartsGrid`, `LabPartsLegend` and `LabPartLook` in Apps/SGit/Sources/Lab/LabDashboard.swift, voicedebrief/VoiceDebrief__App__iOS dev at bfd8650 (v0.1.157). It works through `LabTransferShowing`, so uploads and downloads stay identical. Swift Charts and SwiftUI only.

**The brief, relayed by the lead:** Dinis wants it to read as movement and progress at a glance. Today's colours by attempt: green, yellow, orange, red.

## 1. What a glance must answer, in order

1. **How far along?** The percentage and one bar.
2. **Is it moving?** The speed, and its last two minutes as a line.
3. **Is anything stuck?** Parts waiting, said in words, only when there are any.
4. **When will it finish?** Time left and the clock time it will be done.
5. **How hard was it?** The parts grid, coloured by attempts.

## 2. What changes, and why

| Today | Proposed | Why |
|---|---|---|
| 8 equal tiles in two rows, numbers in green, blue, red | One composition bar with one line of counts, then three time tiles | Nothing leads today; coloured numerals are low contrast and carry meaning by colour alone |
| `ProgressView` turns orange when parts wait | The bar shows sent, moving, waiting and to do as segments | One bar says progress and state together |
| Speed as two numbers | A 2-minute speed line with the average as a dashed rule, and the number now beside it | Movement is a line going on, not a number changing |
| Red means both "4+ attempts" and "waiting" | Waiting is red **with diagonal stripes** and a pause in the count line; 4+ is plain red | Two meanings, two marks |
| Yellow squares on white (1.8:1) | A 1 pt darker outline on every filled square in light mode | Squares stay visible against white |
| Moving squares fill once a second | Fill animates linearly over the second; moving squares pulse gently | The grid moves; Reduce Motion turns both off |

## 3. Layout (top to bottom; 390 pt wide, 16 pt side margins, 10 pt spacing)

### 3.1 Headline row
`run.headline` (`.headline`, one line) on the left; the percentage on the right, `.system(size: 40, weight: .bold, design: .rounded).monospacedDigit()`. Under them, `.caption.monospacedDigit()`, `.secondary`: "312 MiB of 500 MiB".

### 3.2 Composition bar (replaces `ProgressView` and the first row of tiles)
One `Chart` with a single row, 14 pt high, corner radius 7, four stacked `BarMark`s in this fixed order: **sent** (`doneParts`), **moving** (`movingParts`), **waiting** (`waitingParts`), **to do** (the rest). Use part counts, not bytes, so it matches the grid below. 1 pt surface gaps between segments.
- sent: AccentColor; moving: AccentColor at 45 % opacity; waiting: Critical with the stripe texture (3.6); to do: `Color(.tertiarySystemFill)`.
- `.chartXAxis(.hidden)`, `.chartYAxis(.hidden)`, `.chartLegend(.hidden)`.
- Under it, one line, `.footnote.monospacedDigit()`: "**62** sent · **4** moving · **2** waiting · **32** to do". The waiting item appears only when there are waiting parts, with `pause.circle.fill` before it in Critical. Numbers `.primary` semibold, words `.secondary`.

### 3.3 Speed line (new)
- Left: a `Chart` 56 pt high: `AreaMark` (AccentColor at 18 %) under a `LineMark` (AccentColor, 2 pt, `.interpolationMethod(.monotone)`) of the last 120 one-second samples of `liveMbps`; a dashed `RuleMark(y: averageMbps)` in `.secondary` (dash [4, 3]). No axes; y from 0. While parts wait, the line drops to 0, which is the honest picture.
- Right, 96 pt wide: `liveMbps` as `.title.bold().monospacedDigit()` over "Mbit/s now" (`.caption`, `.secondary`), and "avg 58.3" (`.caption.monospacedDigit()`, `.secondary`).
- Data: a small ring buffer of `(Date, Double)` appended on each `TimelineView` tick inside the view (`@State`, capped at 120). No change to `LabTransferShowing` needed.

### 3.4 Time tiles (replaces the second row of tiles)
Three tiles, equal width, `.quaternary` at 50 % background, radius 8: **elapsed** `LabFormat.clock(elapsed)`, **left** `secondsLeft` (or "–"), **done at** the clock time `Date.now + secondsLeft` formatted `.dateTime.hour().minute()` (or "–"). Value `.callout.weight(.semibold).monospacedDigit()` in `.primary`; label `.caption2`, `.secondary`.

### 3.5 Retry line (only when `retryAt` is set)
`Label("Trying 2 waiting parts again in 12 s", systemImage: "arrow.clockwise")`, `.caption`, icon in Critical, text in `.primary`, with a trailing **Try now** button (`.bordered`, `.mini`) calling `retryNow()`. Today this lives only in the part sheet; at a glance it belongs here.

### 3.6 Parts grid
Keep `LabPartsGrid`: square sizes (20, 14, 10 pt by count), 3 pt spacing, bottom-up fill, tap for `LabPartSheet`. Changes:
- **Colours by attempts** (Dinis's model, kept): 1st Good, 2nd Warning, 3rd Serious, 4th or more Critical (values in section 4).
- **Waiting (`.held`)**: Critical fill with 45° stripes in a darker tone (draw with a `Canvas` or a tiled `Path`; at 10 pt squares, two stripes are enough). The only striped state.
- **To do** (`.waiting`, `.failed` before retry): `Color(.tertiarySystemFill)`. **Encrypting / ready**: the same fill with a 1.5 pt `.secondary` outline (as today, but in `.secondary`, not gray at 50 %).
- **Moving**: the attempt colour fills from the bottom; 1.5 pt outline in the same colour; the fill height animates with `.animation(.linear(duration: 1), value: fill)`; opacity pulses 0.65 to 1 over 1.2 s with `.repeatForever(autoreverses: true)`. Both off when `accessibilityReduceMotion` is on.
- **Light mode outline**: every filled square gets a 1 pt inner stroke of `.black.opacity(0.18)`, so Warning (yellow) holds 3:1 against white. Not in dark mode.
- VoiceOver: keep the per-part label; add a grid-level summary as the container's label: "100 parts: 62 sent, 4 moving, 2 waiting; 9 needed a second try, 2 a third".

### 3.7 Legend
One line, `.caption2`, `.secondary`, swatches 9 × 9 radius 2 with the same outline rule: **to do**, **1st try**, **2nd**, **3rd**, **4th+**, **waiting** (striped swatch). Wraps to two lines at large type.

### 3.8 Last line
Keep `lastLine` (`.caption2.monospaced()`, `.secondary`, two lines).

## 4. Colour

Text never wears a status or series colour; status colours always come with a word or an icon. Assets (Any and Dark the same, as status colours are fixed): Good #0AAC23, Warning #FBB315, Serious #F18A59, Critical #DC3C3D. AccentColor as in the POC 9 spec: #0060DF light, #4DA3FF dark. On white, Warning and Serious are below 3:1 by nature, hence the outline (3.6) and the words in the legend and count line.

## 5. States

- **Preparing / encrypting**: bar all "to do"; speed line flat with "Preparing" in place of the number; grid squares outlined as they become ready.
- **Waiting to try again**: the headline says so (as today); the count line shows the pause item; the retry line with Try now.
- **Done**: the percentage becomes a `checkmark.circle.fill` in Good beside "Sent" or "Received"; the speed line freezes; "done at" becomes "took 4:12".
- **Failed or stopped**: the headline and the last line explain; the grid keeps its state so you can see where it stopped.

## 6. Accessibility

Dynamic Type: the headline row wraps the percentage below the headline at accessibility sizes; time tiles become a vertical list via `ViewThatFits`. Speed chart: `.accessibilityLabel("Speed now 64.6 megabits per second, average 58.3")`. Tap targets 44 pt (grid squares are smaller: the sheet is also reachable from a "Parts" list for VoiceOver users via the container's rotor actions).
