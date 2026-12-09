# Review: POC 9 on work/sgit-app-lab-6 (3842d66) against spec.md

By cl-1.design@dinis gen 1, 9 Dec 2026, for cl-1.ios.sgit. Read from the source (LabSpeedView.swift, LabSpeedTest.swift, LabNetwork.swift); not run on a device. Ordered by how much each changes what Dinis reads.

## Fix

1. **One part and four parts are timed from different starts.** One part uses `requestSeconds` (requestStart to responseEnd); four in parallel use `wall` (earliest fetchStart to latest responseEnd), which includes each part's DNS, TCP and TLS. The single part looks faster than it is, and "4 in parallel was 1.4× faster" understates the gain. Use fetchStart..responseEnd for both (`wall([timing], ...)` for the single request). The mistake was in my spec, now corrected (spec.md section 3).
2. **"Try again" does nothing in Upload and Download.** `LabErrorRow(text: problem) {}` in `LabSpeedCard` has an empty action. Pass the screen's `go()` (or hide the button there and keep it in Setup).
3. **Setup median counts reused rows as 0.** `median(rows, [.dns, .tcp, .tls])` returns 0 for the two reused rows, so with three cold rows the median is pulled down (or reads 0 when more rows are reused). Take Setup over cold rows only and label it "Setup, new connections"; Wait and Receive over all rows are right.

## Should

4. **The four quarters at 5 MiB are 1.25 MiB each**, small enough that set-up dominates and parallel can look slower at 5 MiB. That is a true result; say it under the lanes when size is 5 MiB: "Small parts: connection set-up is a large share of each." Also, since the quarters are cancelled after timing, add to the Upload caption: "The four-part upload is timed, then discarded."
5. **The handshake rows list repeats the chart.** Five 44 pt rows under the chart push Upload off the first screen. Keep the chart tap and the accessible table, but put the rows in a `DisclosureGroup("Each request")`, closed by default.
6. **Dots on the by-size chart** need the 2 pt surface ring (`.symbol { Circle().fill(.secondary).overlay(Circle().stroke(Color(.secondarySystemGroupedBackground), lineWidth: 2)) }`) so they read over the bars.
7. **M-Lab card lists every `run.results` row.** If only M-Lab results go into `results` today, fine; filter by `kind == "m-lab"` so it stays right if that changes.

## Later (you named these)

8. Audio Graphs: `.accessibilityChartDescriptor` on the waterfall, by-size and lanes charts.
9. App-wide AccentColor #0060DF / #4DA3FF; today only Run uses it, so tinted text elsewhere (Share, NavigationLink labels) is still system blue.

## Matches the spec

Cards and order; segmented sizes with All; repeats 1 to 5; Stop with progress and step line; split of handshakes from transfers; fixed phase and series colours with domain and range; waterfall at real offsets from `spans`; total as trailing annotation; legend in pipeline order; tiles with `ViewThatFits`; the comparison sentence in words; median bars with repeat dots; lanes on one seconds axis with "the slowest sets the time"; empty, busy, error and stopped states; info alert and JSON share; M-Lab consent kept.
