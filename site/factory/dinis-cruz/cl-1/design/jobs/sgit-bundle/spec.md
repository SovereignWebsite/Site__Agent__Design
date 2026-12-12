# SGit: a job of many files, sent as one bundle, design spec

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 12 Dec 2026. Mock-up (light and dark, names and figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**Basis.** Dinis's decision as recorded by the lead (AgileCell__App__SGit-iOS decisions/2026-12-12__home-jobs-card.md, 3e6e159), verbatim: "Tabs, bundle for now, and yes to the card": a job of many files is one bundle in one transfer, one link. **Shape** from the small business's second pass (research/clients/small-business/2026-12-11__client-page-and-what-a-job-is.md): a job is one client, one piece of work, 1 to 60 files; named "Hale kitchen, December 2026"; documents first, then a photo gallery; "Download everything" as one file named after the job; previews straight away; JPEG for clients with old laptops; 7, 14 or 30 days; a way back. **Builds on** the send sheet, link-control, tabs and recipient-page specs.

## 1. The idea in one line

**A job is a named envelope.** The sender picks files, names the envelope once, and sends one link; the recipient sees the name, the documents to act on, and the pictures to look at, before anything big comes down.

## 2. Picking the files

- **From Files**: **Select** (top left), tick files (circles on the thumbnails), then **Send 42** in the bottom toolbar. One file selected opens the ordinary send sheet; two or more open it in job mode.
- **From Photos, straight into a job**: "+" menu, **New job from Photos**: a `PhotosPicker` with no selection limit. The photos are copied in only for the send (temporary) and are not added to Files, since they are already in Photos (small business: "the 40 photos don't need to stay in the app"). Files can be added from Files in the same sheet with **Add from Files**.
- Order inside the job: **documents first** (PDFs and other non-media, by name), then **photos and videos** by date taken. The sender does not sort anything.

## 3. The send sheet in job mode (changes from the send-sheet spec)

1. **Header**: a strip of the first five thumbnails, then "2 documents, 40 photos · 312 MB" and **Edit** (a list to remove items).
2. **Name**: a text field, required for two or more files, placeholder "Hale kitchen, December 2026". Suggested from the last job sent to the same **For** name, with this month. This is the bundle's name everywhere: Sent row, In motion card, the recipient's page, and the "Download everything" file ("Hale kitchen, December 2026.zip").
3. **For** and **Note**: the For name (with suggestions from earlier sends) and an optional note, which the sheet remembers ("Hi Jo, here's the signed contract..."). Both go in the card (section 6), never to the server in clear.
4. **Your name**: shown read-only, from Settings ("Your name or business name, shown to people you send to"); "Set your name" when empty.
5. **Photos**: **As JPEG, so they open everywhere** (default on for jobs; HEIC to JPEG at quality 0.85, metadata removed) and **Size**: Full or Large (2048 px on the long side, about a third of the bytes). Videos use the existing smaller-copy choice, once for all.
6. **What will happen** and **The link**: as the send sheet, with **14 days** added to the choices (1, 7, 14, 30) and default 14 in job mode (the small business: "a contract until it's signed and back ... 14 days to be safe"); single files keep 7.
7. **Button**: **Send job · 42 files · 312 MB**.

## 4. While it sends, and after

- One bar for the whole job, in two stages named in words: "**Packing** 12 of 42" (copies, JPEG, metadata, sealing) then "**Sending** · 41% · 3 minutes left". The In motion card and the Sent row show the job's name.
- **Sent sheet**: the job's name, "42 files · 312 MB", the link with Copy and Share (message: "Example Kitchens has sent you 42 files: Hale kitchen, December 2026. Tap to open them: [link] Only people with this link can open them. Available until Friday 26 December."), works until, downloads, Stop.
- **Free up space** (on the Sent sheet and the job's page): "Remove the copies made for this send (312 MB). The record and the link stay." Temporary Photos copies are removed by default once sent; files from Files are never removed by this.

## 5. The job in Sent

One row (tabs spec 3): name, "42 files · Works until Fri 26 Dec · downloaded twice". Its page is the link page plus a **Files in this job** section (documents, then a thumbnail grid), each tapping to its file page if it is still on the phone.

## 6. What makes the recipient's page possible: the card, for a job

The card (recipient-page spec section 2; Dinis: "yes to the card") grows a **manifest** for a job: the job's name, the sender's name and note, and per entry: name, kind, size, pages (documents) or pixel size (photos), and a small preview (about 240 px, JPEG, around 10 KB; 42 previews is about 0.4 MB). The page draws the documents list and the gallery from the card alone, before any of the bundle comes down.

**Recommendation for the bundle format** (the lead's and the SG/Send team's call): seal **each entry on its own** inside the one transfer and keep each entry's offset and length in the card's manifest. Then **View** one photo or the contract fetches only its own bytes with a range request on the transfer's download URL, and **Download everything** fetches the lot. If the bundle is sealed as one piece instead, every View waits for the whole bundle; the page must then say so on the first button ("Get all 42 files, 312 MB, then view"), and the gallery stays previews only until it has arrived.

## 7. The recipient's page for a job (send.sgit.ai; a proposal for its owners)

Top to bottom, on a phone, nothing above the first line (the small business's layout, kept):

1. "**Example Kitchens** has sent you 42 files", then the job's name, then the note as a quotation.
2. **View the photos** (primary; opens a swipeable full-screen gallery, each with **Save to Photos**), then **Download everything** ("Hale kitchen, December 2026.zip · 312 MB").
3. **Documents**: each a row with its name, "PDF, 2 pages", **View** and **Download**.
4. **Photos**: a three-column grid of the previews from the card; tapping one opens the gallery there.
5. **Send a file back to Example Kitchens** (once the server and card support it; layout room now).
6. "Available until Friday 26 December. Only people with this link can open it." and, if the sender set a limit, "You can download this 3 times." Then "How this works" and, small, "Sent securely with SGit".

States as the recipient-page spec section 0 (ready, dropped, no longer available), with "files" for "video".

## 8. Not in this spec
A vault with a read link for jobs that grow over time (Dinis: "for now"); per-file stop inside a job (the link is one, so Stop ends the whole job).
