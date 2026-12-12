# SGit: a job of many files, sent as one bundle, design spec (revision 2)

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 12 Dec 2026. Mock-up (light and dark, names and figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Basis.** Dinis's decision as recorded by the lead (AgileCell__App__SGit-iOS decisions/2026-12-12__home-jobs-card.md, 3e6e159), verbatim: "Tabs, bundle for now, and yes to the card". **Inputs**: the small business's second pass (research/clients/small-business/2026-12-11__client-page-and-what-a-job-is.md); UX panel round 2 (research/ux/2026-12-12__round-2-the-bundle.md, 33270be and c0d0797, from cl-1.ios.ux-research); the lead's format (research/engineering/2026-12-12__bundle-and-card-format.md, 1e60ee9): one transfer; entry 0 is the card (sender's name, note, job name, previews allowed, the index with each file's name, type, size, SHA-256, offset and length, and thumbnails for the first 60 files, under 2 MB); every file sealed on its own and fetched by range; a single file is a bundle of one.

**Revision 2 changes**: the job's name is never suggested from a person or a place; the sender's order is kept; privacy defaults widened (PDFs too, No previews); per-file choices behind a tap; no reply button for now; the recipient's buttons depend on the device; download limits counted at opening; thumbnails stop at 60; every send carries a card.

## 1. The idea in one line

**A job is a named envelope.** The sender picks files, names the envelope once, and sends one link; the recipient sees who sent it, the name, the documents to act on and the pictures to look at, before anything big comes down.

## 2. Picking

- **Files, Select**: tick files, then **Send 42** in the bottom toolbar. Two or more make a job.
- **Files, "+", From Photos or From Files**: both allow many at once; choosing more than one offers **Send them as one job** after they come in.
- Copies made only for a send (from Photos, JPEG, smaller) are temporary; Free up space (section 5) clears them.

## 3. The job sheet (the send sheet, grown)

1. **The list**, in the sender's order: thumbnail, name, size; **move up** and **remove** in Edit. The recipient's page groups documents first anyway (section 7), so the sender need not sort.
2. **Name**: required for a job. Suggested from the dates only ("Photos and documents, 12 December"), never from a person or a place; for a known client (a For name sent to before), last time's name is offered instead. It names the Sent row, the In motion card, the recipient's page and any download.
3. **For**, **Note**, **Your name** (from Settings, set once). With a PDF in the job, the note offers a helper line: **"Sign it and email it back to me."** (there is no way back on the page for now).
4. **What will happen**: one block for the whole job (size, time, mobile data, lock).
5. **For the whole job** (a grouped card):
   - **Remove location and camera details**: on, for every file, PDFs included (author and creator app).
   - **Send photos as JPEG**: on ("so they open everywhere").
   - **Make the videos easier to download**: offered when a video is large; makes a smaller copy as in the send sheet.
   - **No previews**: off; turn on for a sensitive job. Then the card carries no thumbnails, and files travel under plain sending names ("Document 1.jpg", "Interview.mov", "Notes.pdf"), the real names staying on the phone.
6. **Per file, behind a tap** on its row: Keep as it is; Smaller copy (video); Name it for sending.
7. **The link**: works for 1, 7, 14 or 30 days (14 by default for a job; 7 for one file); Downloads. With a limit, the sheet says: **"Opening the page counts, even if nothing is saved."**
8. **Button**: **Send job · 42 files · 312 MB**.

Every send carries a card (a single file is a bundle of one), so the single-file sheet also shows Your name and Note.

## 4. While it sends

One bar, two stages in words: "**Packing** 12 of 42" then "**Sending** · 41% · 3 minutes left". One link. The In motion card and the Sent row use the job's name.

## 5. After

- **Sent sheet**: the job's name, "42 files · 312 MB", the link with Copy and Share (message: "Example Kitchens has sent you 42 files: [job name]. Tap to open them: [link] Only people with this link can open them. Available until Friday 26 December."), works until, the count, **Stop** (ends the whole job).
- **Count words** in the app, for a job: **"opened or downloaded 3 times"** (one visit asks for one address; opening the page counts).
- **Free up space**: "Remove the copies made for this send (312 MB). The record and the link stay." Never removes files from Files.
- **Sent tab**: one row per job (tabs spec 3); its page is the link page plus **Files in this job**.

## 6. The card for a job (the lead's format, in these words)

Entry 0: sender's name, note, job name, `previews` (true or false), and the index. Thumbnails (about 240 px JPEG) for the **first 60** files only; the card stays **under 2 MB**. With No previews: no thumbnails and sending names only. Words on the page come from the card; nothing about the files is in clear on the server.

## 7. The recipient's page for a job (send.sgit.ai; a proposal for its owners)

Top to bottom, on a phone:

1. "**Example Kitchens** sent you 42 files" (or "sent you photos and videos" when that is all there is), the job's name, the note.
2. A summary line: "2 documents, 40 photos · 312 MB · works until Friday 26 December".
3. With **one download allowed**, before anything else: "**You can open this once. Save what you need now.**"
4. **Documents** first, each with its name, "PDF, 2 pages" and **View**.
5. **Photos and videos** as tiles (videos with their length), tap to swipe full screen. After 60: "**and 12 more photos**", as a plain list (type and size), with plain tiles where there is no picture. With No previews: a plain list throughout and "**Previews turned off by the sender**".
6. **A large video** gets its own line, "Video · 2 GB · about 20 minutes", with **Watch** and **Save**, and stays out of the all-at-once buttons.
7. **Buttons by device**:
   - Phone: **Save all photos** (the browser's share sheet, "Save 40 images"; no album is promised: an album needs the app to open the link, which is not built) and **Save the documents** (to Files). With No previews, everything goes to Files.
   - Laptop: **Download everything** as "[job name].zip" when it is small; otherwise each file in turn, named after the job, each with its own progress and resume.
8. "Works until Friday 26 December" and the one safety sentence ("Only people with this link can open them"). **No reply button** for now.
9. **Failures name the file and keep the rest**: "One video did not arrive. **Try again**". **Too big for this device**, said before starting: "Open this on a computer or in the SGit app."
10. Footer: "How this works · Sent securely with SGit".

## 8. Open with the lead (from round 2's last section)
Stripping PDFs on the phone (which fields, and that the result still opens), large files in the browser (memory while decrypting a 2 GB entry), and saving to Photos from a web page beyond the share sheet.
