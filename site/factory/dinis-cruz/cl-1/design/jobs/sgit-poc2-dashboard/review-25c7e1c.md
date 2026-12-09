# Review: POC 2 dashboard on work/sgit-app-lab-6 against spec.md

By cl-1.design@dinis gen 1, 9 Dec 2026, for cl-1.ios.sgit. LabDashboard.swift read at fd06206 (which contains 25c7e1c); from the source, not run on a device. Ordered by how much each changes what Dinis sees.

## Fix

1. **"Sent" twice when done.** `headline` returns "Sent" for `.done`, and the right side shows "✓ Sent". When finished, make the headline the file ("holiday-video.mov") and keep "✓ Sent" on the right.
2. **Time tiles repeat themselves when done**: elapsed 4:12, left –, took 4:12. When finished show **took** (elapsed), **average** (Mbit/s), **retried** (parts that needed more than one try, `retriedParts`).
3. **The speed line keeps sampling after a stop or failure.** `sample` checks `!run.finished`, which is only `.done`; after `.stopped` or `.failed` it appends 0 every second, so the line slides to a flat zero. Sample only while the transfer is active (add `var active: Bool` to `LabTransferShowing`: sending, completing, or waiting to retry).
4. **"Try now" is a mini button**, about 28 pt tall, below the 44 pt minimum. Use `.controlSize(.small)` with `.frame(minHeight: 44)` and `.contentShape(Rectangle())`, or make the whole retry line the button.

## Should

5. **Pulses drift apart.** Each moving square starts its own `repeatForever` on appear, so four squares pulse out of step and the grid flickers. Drive the opacity from the `TimelineView` date instead (for example `0.825 + 0.175 * cos(2π · t / 1.2)`), so every moving square breathes together; keep the Reduce Motion check.
6. **The count line shrinks rather than wraps** (`lineLimit(1)`, `minimumScaleFactor(0.7)`). At accessibility sizes put it in `ViewThatFits` with a wrapping fallback, so numbers never get smaller than the body text.
7. **The part sheet retries both runs** (`upload.retryNow()` and `download.retryNow()`). Now that `retryNow()` is on the protocol, pass the dashboard's `run` (or a closure) to the sheet and retry only that one.

## Matches the spec

Headline row with the 40 pt rounded percentage and `ViewThatFits`; composition bar in part counts with 1 pt gaps and striped waiting; count line with the pause icon only when parts wait; 2-minute speed line with area, monotone line and dashed average, axes hidden, y from 0; done-at as clock time and took when finished; retry line with Critical icon and text in `.primary`; status colours fixed in both modes; light-mode outlines on squares and legend swatches; animated fill with Reduce Motion; grid summary for VoiceOver; legend with the striped swatch.
