# Review: copy-in progress, file rows and the file page on work/sgit-app-lab-7 against spec.md

By cl-1.design@dinis gen 1, 11 Dec 2026, for cl-1.ios.sgit. LabFileView.swift and POC 1 in LabViews.swift read at 5aee3c3 (which contains 0800dd04); from the source, not run on a device. Against spec sections 3.2, 3.3 and 4. The gaps the lead already named (staged words for Photos, hashing bar, the row appearing at once, Sent and received, the tab bar) are not repeated here.

## Fix

1. **Swipe to delete fails silently.** `.onDelete` calls `remove`, which, when the file is busy (`busyReason`), only writes to the log at the bottom of the screen: the row stays, with no word on screen. It also deletes without the confirmation the page asks for. Show the reason in an alert (or the same `problem` line as the page), and confirm before deleting, with the page's wording.
2. **Photos' progress can sit at 0 and jump to 100.** `fraction` trusts `Progress` whenever `totalUnitCount > 0`; Photos often reports a total and then no steps until it is done, so the bar shows 0% for the whole copy. If `fractionCompleted` has not moved in 2 s, switch to the indeterminate bar with the stage in words (spec 3.2) and switch back if it starts moving.
3. **Send encrypted is the fourth row of "Do".** It is the action the app exists for. Put it under the preview as a full-width `.borderedProminent` button (spec 4.3), then Cut and Transcript as secondary, and move Rename, Save to Photos and Delete to the More menu and a last destructive row (spec 4.6). Today Delete appears twice, once in the middle of the actions.
4. **Thumbnails are made again on every scroll.** `LabFileRow` runs `AVAssetImageGenerator` in `.task(id: url)` each time a row appears. Cache by path and modification date (an `NSCache` in `LabFileFacts`), so long lists scroll smoothly and do not decode video frames repeatedly.

## Should

5. **The row says only the size.** Spec 3.3: a meta line from what the page already reads, "1.2 GB · 4K · 60 fps" for video, "4.1 MB · 4032 × 3024" for photos; a duration badge on video thumbnails; 56 pt thumbnails with a 0.5 pt separator border; the name truncated in the middle so the extension stays. Cache the facts with the thumbnail (finding 4).
6. **The SHA-256 is worked out at intake and then forgotten**, so the page asks you to work it out again. Store it with the file at intake (an extended attribute or a small sidecar JSON with the source, "Photos, original" or "Files", and the date), and show it at once with "Checked when it came in" (spec 4.5). The button stays for files without one.
7. **The context menu has only Delete.** Add Send encrypted, Cut, Rename, Share and Save to Photos (spec 3.3), and a leading swipe to Send.
8. **The video is fixed at 260 pt high**, so portrait videos get wide black bars. Size it by the track's shown size (`aspectRatio(width / height)`, capped at 4:5 for portrait).
9. **Messages wear status colours as text**: the problem line in red, "Saved to Photos" in green. Keep the words in `.primary` and colour the icon only; clear "saved" after a few seconds or on the next action.

## Nits

10. Frame rate "60.00 fps": show "60 fps" when whole, "59.94 fps" otherwise.
11. Picture "3840 × 2160": add the familiar name ("4K", "1080p") after it.
12. The image's VoiceOver label "The picture": use the file name and size.

## Matches the spec

Copies go file to file in 8 MiB pieces with bytes, speed and time left for Files; media facts (length, picture, frame rate, codecs, HDR, data rates, sound, recorded date) read without loading the file; the rename keeps the extension and refuses clashes; renaming and deleting refused while an upload of the file is running or can resume, with the reason; the delete confirmation says sent copies stay; the full-screen preview; the file chooser for POC 2 reuses the row.

## Second look at bd37b7a (11 Dec)

All four fixes, five shoulds and three nits are in, read from the source: the Photos stall switches after 2 s and stays switched; delete is confirmed and a busy file's reason shows in an alert; Send encrypted is prominent under the preview; the SHA-256, source and time are stored at intake in `lab/meta/<name>.json`, and the record moves with a rename and goes with a delete; rows have the meta line, badge and 56 pt thumbnails; the video is sized by its aspect up to 460 pt.

One note: `LabRowCache` keeps thumbnails in plain dictionaries that never shrink. Fine for a lab of tens of files; for the file manager, use `NSCache` (it empties itself under memory pressure) or clear the dictionaries on `UIApplication.didReceiveMemoryWarningNotification`.

Still open (the lead's list): the copying row in the list, Sent and received on the file page, the hashing bar, and the tab bar (Dinis's call).
