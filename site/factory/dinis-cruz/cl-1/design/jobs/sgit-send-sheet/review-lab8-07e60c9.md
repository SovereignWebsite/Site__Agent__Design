# Review: the send sheet and Sent sheet on work/sgit-app-lab-8 (07e60c9) against spec.md

By cl-1.design@dinis gen 1, 11 Dec 2026, for cl-1.ios.sgit. LabSendSheet.swift read in full, with the calls it makes into LabUploadRun.swift; from the source, not run on a device.

## Fix

1. **Removing location re-encodes the photo.** `LabStrip.image` uses `CGImageDestinationAddImageFromSource`, which decodes and compresses the picture again (a quality loss on every HEIC or JPEG, and slow on large ones). Use `CGImageDestinationCopyImageSource` with the source's metadata minus GPS, Exif, TIFF maker fields and IPTC (`kCGImageDestinationMetadata` with a cleaned `CGImageMetadata`, `kCGImageDestinationMergeMetadata: false`, `kCGImageMetadataShouldExcludeGPS: true`), which rewrites the metadata without touching the pixels. Keep the top-level orientation. Check on device that the output's size and hash of the image data match the original's.
2. **Making a smaller copy shows a spinner, and Cancel is disabled meanwhile.** For a 2 to 3 GB video the export takes minutes. Show its progress as a bar ("Making a smaller copy · 41%") from the export session's progress, and let Cancel stop the export and close the sheet (delete the half-made copy).
3. **"Downloads: 1 so far" when nobody has opened it, if the app's own check counted.** POC 2's Verify (`LabUploadRun.verify`, called from `LabViews.swift:481`) downloads the transfer back. If those ranged GETs count, the sender sees a download that was their own, which the family read as "someone already looked"; worse, with **Downloads: 1** chosen, Verify could use up the only download. Check on dev.send.sgraph.ai whether ranged GETs count. If they do: disable Verify when a limit is set, and subtract the app's own verify from the count it shows.
4. **Share sends the bare link.** `ShareLink(item: link)` gives the recipient a 60-character link with nothing around it, the thing the family said looks like a scam. Share a message with it (recipient spec section 0): "Here is a private video for you. Tap the link to watch it. Only people with this link can open it. It works until Thursday 18 December." followed by the link (`ShareLink(item: link, message: Text(...))`, or share one string with both so every app keeps the words). Let the sender edit it before sharing when there is time; the default alone is already a big step.

## Should

5. **Offer only copies that are smaller.** The 1080p and 720p estimates can be close to, or above, the original for a 1080p or 720p source. Leave out any choice whose estimate is over 80 % of the original's size; when none remain, do not show "Send a smaller copy?" at all.
6. **Thirty days**: confirm the server accepts an `expires_at` 30 days out (the spec says offer only what it accepts); if it caps lower, the segmented choice should show the cap.
7. **"Stopped" lives only in the sheet's state.** After Done, nothing remembers it was stopped by you rather than ended. Record the stop time with the transfer (the journal), so history and the link page can say "Stopped by you, 11 Dec 22:50" (link-control spec section 2).
8. **The copy choice is shown twice**: a segmented picker and, under it, a row per option with its size and time. Keep one: the rows, as a `Picker` with `.inline` style (each row its title and "about 310 MB, 4 minutes", a tick on the chosen one). It reads better with VoiceOver and at large type.

## Matches the spec

Sheet with Cancel and a pinned button that names what it does; time only from this phone's last upload on the same kind of network, "Time depends on your connection" otherwise; the lock line from the continued-processing setting; the hour warning past 45 minutes; the smaller copy from the export's own estimate, made under a background task with `forSharing()` metadata; per-send Send now or Wait for Wi-Fi; 1, 7 or 30 days with the end date, and the downloads limit; "Kept" for an untouched original video, honestly; the Lock Screen line; Advanced closed with server, part size, parts and screen; the access key sent to Settings. Sent sheet: link, Copy (as a secret), Share, QR behind a tap, works until, the real count, Stop confirmed with "cannot be undone" and "anyone who already downloaded keeps their copy", and the disabled row with its reason for older links.

## The lead's answer (20e1ff9, as reported, not yet read)

All four fixes and two shoulds done: metadata copied without re-encoding; export progress with Cancel; each `GET presigned/download-url` counts (checked on dev, 2 to 3), so Verify is subtracted as the sender's own and switched off under a download limit; Share carries a message; copies over 80 % dropped; one inline picker. The server accepts 30 days (and 90). Open: "stopped by you" in the journal, with the link-control build.

One note on the share words: "I've sent you a file with SGit. Tap to open it: [link] Only people with this link can open it." leaves out the end date the family asked for ("It works until [date]."), and "a file" can name the kind when known ("a video", "a photo", "a PDF").
