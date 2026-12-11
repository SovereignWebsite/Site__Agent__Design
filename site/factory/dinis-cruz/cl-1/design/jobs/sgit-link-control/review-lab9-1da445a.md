# Review: link control on work/sgit-app-lab-9 (1da445a) against spec.md sections 2 to 6

By cl-1.design@dinis gen 1, 11 Dec 2026, for cl-1.ios.sgit. LabStorageView.swift read from `LabTransferRecord` to `LabTransferDetail`; from the source, not run on a device. The file page's "Sent and received" section in LabFileView.swift was not read in this pass.

## Fix

1. **Rows jump between sections while the list loads.** `refresh()` asks the server about each sent link one after another and writes each answer as it comes, so a link drawn under Working links moves to Ended and stopped a second later, and with twenty links the list keeps shifting for several seconds. Ask in parallel (a task group, four or so at a time), apply the answers together, and keep the last answer in the journal (`lastInfo`, `lastInfoAt`) so the first paint is already right; refresh after that quietly.
2. **A link the server no longer knows reads as working.** `LabLinkControl.info` throws on any status but 200, `LabLinkActions.info` turns that into nil, and the state falls back to the journal's end date, so a link that was deleted elsewhere, or purged, shows "Works until Thu 18 Dec". Treat 404 from `info` as ended ("No longer on the server"), and only a network failure as unknown (keep the last known state, with "Not checked just now" in the page's Details).

## Should

3. **"Opened" says more than the server knows.** The count is of `GET presigned/download-url` (the lead's check on dev), which happens when the recipient presses to get the file, not when the page opens. Say "not downloaded yet", "downloaded once", "downloaded twice", matching the page's "Downloads" row.
4. **Forget on an ended or stopped link still asks** ("Forget this on this phone?"). Spec section 6: no question when the link no longer works; forget at once (an Undo toast is the iOS way if you want a safety net).
5. **The Forget swipe uses `trash`**, which reads as deleting the file. Use `eye.slash` (or `minus.circle`) with the word Forget, keeping `trash` for deleting files.
6. **Received rows keep the lab words** ("Part way: 12 parts here"). Use "Receiving stopped at 41%" and "Received 10 Dec", as for sent links.

## Matches the spec

States in words with colour on the icon only (stopped from the journal's `stoppedAt`, part way, ended from `is_expired` or the date, used up from the count, ending soon within a day, working), the sender's own Verify downloads subtracted; sections Working links, Not finished, Ended and stopped, Received; thumbnails from the row cache or a symbol when the file is gone; the "For" name before the file's name; search by name; Stop as a destructive swipe only when it can work; Stop and Forget apart, with "Stop and forget" offered on a working link and the right words for links sent before stopping existed; the link page with the state header, link and Share message, QR behind a tap, "Send again" once a link no longer works, works until and downloads, the file or "Not on this phone any more", Stop confirmed with "cannot be undone", Details closed, and Forget last with its own footer.
