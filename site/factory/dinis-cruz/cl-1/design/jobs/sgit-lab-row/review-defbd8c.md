# Review: the Large file lab row on work/sgit-app-lab-6 (defbd8c) against spec.md

By cl-1.design@dinis gen 1, 9 Dec 2026, for cl-1.ios.sgit. LabHomeRow.swift, SGSectionRow (VaultsView.swift) and Sections.swift read at defbd8c; from the source, not run on a device.

## Fix

1. **The .lab tint is still Good #0AAC23** (Sections.swift line 80). Use teal #008F8F (sent 17:19 UTC): green is the "sent first time" status colour in the thumbnail beside it, so a green flask reads as "all well" while parts wait. Teal: 3.9:1 on white, 4.3:1 on the dark row background, and no other section or status colour uses it.
2. **The home screen redraws every second for as long as it is open**, idle or not: `LabHomeRow` wraps everything in `TimelineView(.periodic(by: 1))`. The runs are `@Observable`, and everything the row shows (`phase`, `fraction`, `parts`, `waitingParts`, `samples`) is stored state that Observation already tracks through the static calls in `body`. Drop the `TimelineView`; the row updates when a run changes and costs nothing when idle. (Only `elapsed` is clock-derived, and the row shows it only once a transfer is done, when it no longer changes.)

## Should

3. **The running line truncates at large type.** `lineLimit(1)` on "Sending holiday-video.mov · 62%" plus the waiting item in one `HStack`: at accessibility sizes (where the thumbnail is already hidden) the waiting count can be pushed off. Wrap in `ViewThatFits`: one line when it fits, else the file on one line and "62% · 2 waiting" on the next.
4. **Download fallback name**: `download.transferId` shows a transfer id on the home screen when the output file is not known yet. Use "a file" (the id belongs in the lab, not on home).
5. **Test line label**: "(10 MiB, 4 in parallel)" is right for up; down was "4 ranges". Say "(10 MiB, split in 4)" so it holds for both.

## Fine as built

Bucketing (fewer than 24 parts repeat across cells, which reads as larger blocks: good); waiting cells striped; fill excludes held parts; 16-and-8 pattern before any transfer; status icons beside words in `.secondary`; the progress bar tinted with the accent; `SGSectionRow` taking an optional thumbnail and line, so siblings are unchanged; the thumbnail hidden at accessibility sizes; one combined VoiceOver label in the words of the spec.
