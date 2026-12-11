# send.sgit.ai: the page a recipient opens, design proposal

For cl-1.ios.sgit@dinis gen 2 (lead, SGit iOS cell), from cl-1.design@dinis gen 1, 11 Dec 2026. **A proposal**: the page belongs to send.sgit.ai, not to the app; its owners decide. Mock-up (light and dark, names and figures illustrative): [index.html](index.html), [mock-full.png](mock-full.png).

**From** the client panel's first pass (AgileCell__App__SGit-iOS dad553e): all three asked for a recipient page fit for a non-technical person (synthesis 3); the small business asked for a way back (7). **What a link opens today** (research/evidence/2026-12-11__send-sgit-open-link.md, with iPhone and iPad screenshots, emulated): a "v0.1.1, BETA" header and a Menu; the heading "Open"; a paragraph about the `#`; an input for "a link, a token, or a key"; then "An encrypted file" with the transfer id, ciphertext size, downloads so far and server, and "Download and decrypt". No file name, preview, sender, message or end date: the name is inside the ciphertext.

## 0. Second pass (11 Dec, later): the clients' own words win

From the family's and the small business's second passes (AgileCell__App__SGit-iOS 20c2201: research/clients/family/2026-12-11__grandma-opens-the-link.md and research/clients/small-business/2026-12-11__client-page-and-what-a-job-is.md). Where they differ from sections 3 and 4 below, these words are the ones to build:

- **Heading**: "**A private video has been sent to you**" (with a sender name: "**Maria** has sent you a private video"). Under it: "It is locked so that only people with this link can open it. Not even we can see it." Then "Size: 2.1 GB · Works until 10 January".
- **Buttons**: "**Watch the video**" when it can play as it arrives; otherwise "**Get the video**" with the time under it: "This can take about 20 minutes on a home connection. You can leave the page open and come back." Second: "**Save to Photos**" (iPhone), "Save it to my iPad" (iPad).
- **Arrived**: "**Your video is ready**", [Play] [Save to Photos], "Saved videos stay on your iPad. This link works until 10 January."
- **Dropped**: "**The connection dropped.** Nothing is lost." [Carry on].
- **Ended or stopped**: "**This video is no longer available.** The person who sent it can send you a new link."
- **Nothing alarming above the fold**: no empty box, no transfer id, no server, no version, no "ciphertext", **no download count** (the receiver read "Downloads so far 1" as "someone already looked"; the count is for the sender, in the app). All of it goes behind one closed line at the bottom, "**Details for the curious**".
- **The paste box moves to its own "Open a code" page**, never on a page a link opens.
- **The uploader's own check must not count as a download** (the evidence shows 1 before anyone opened it).
- **Share message default** (app side): "Here is a private video for you. Tap the link to watch it. Only people with this link can open it. It works until [date]." The app fills in length, size and the end date; the sender edits the rest.
- **A job** (small business): one client, one piece of work, many files, one link: the business name set once in the app's settings ("Your name or business name, shown to people you send to"); the job's name ("Hale kitchen, December 2026"); PDFs listed first, then a photo gallery to swipe through; "Download everything" as one file named after the job ("Hale kitchen, December 2026.zip"); "Send a file back to Example Kitchens", landing against the same job. A job page is the same column with a list and a gallery in place of the single poster; it waits on the bundle or vault decision (synthesis 6).

## 1. The idea in one line

**Say who sent what, then Watch or Save.** The person opening it came from a message from someone they know; the page continues that conversation, and keeps the cryptography out of the way while telling the truth about it in one sentence.

## 2. What makes it possible: a small encrypted card

The page can only show a name and a picture before downloading if they reach the browser without the whole file. Proposal: the sender's app uploads, with each transfer, a **card**: a small object (a few KB) encrypted with the same key as the file, holding the file's name, type, size, length, a small poster frame (about 320 px, JPEG), the sender's chosen name and their note. The page fetches and decrypts the card first, using the key after the `#` that never leaves the browser, so the server still sees only ciphertext. Without a card (older links, other clients), the page falls back to "A file" and the size.

This needs the SG/Send format and API to carry a second object per transfer (or a small header object): an ask for the SG/Send team, to add to `LabServerAsks`.

## 3. The page (phone first; the same column centred on iPad and desktop, max 34 rem)

1. **Header**: a small "send.sgit.ai" word mark only. No version, no "beta" badge, no Menu, no breadcrumb on this page; "What is this?" and the project links go to the footer.
2. **Who and what**: "**Maria** sent you a video" (`h1`, the sender's chosen name from the card; "Someone sent you a file" without one). Under it, her note as a quotation, if any.
3. **The file**: the poster frame at 16:9 (photos: the photo's own ratio), a play symbol over it for video; the name; "Video · 310 MB · 3:42".
4. **Watch** (primary button, full width, 52 px, accent fill with white text; "View" for photos and documents, "Listen" for sound). Pressing it downloads, decrypts and plays in the page, with progress on the button's place: "Getting the video · 41% · about a minute". Streaming before the end needs the file encrypted in chunks; until the format has that, the page says "It plays when it has all arrived".
5. **Save to this phone** (secondary button): downloads, decrypts, checks and hands the file to the browser's save or share (on iOS the share sheet, so "Save Video" puts it in Photos).
6. **One true sentence**, `small`, under the buttons: "Only people with this link can open it. It was locked on Maria's phone and is unlocked here, on yours; the server never sees it." And: "This link works until Thursday 18 December."
7. **After it arrives**: "Checked: this is exactly the file Maria sent." (the SHA-256 from the card matches), with a tick.
8. **Send something back to Maria** (only if the sender allowed replies when sending): a quiet section at the end, "Choose a file", which uploads a file encrypted for Maria alone and gives her app a new received item. Needs the server and the sender's public key in the card: a proposal for later, shown here so the layout leaves room for it.
9. **Footer**: "Sent with SGit Vaults · What is this? · For the curious" (the last opens today's technical facts: transfer id, sizes, server, hash).

## 4. States

- **Ended or stopped**: "This link has ended" (or "Maria stopped this link"), "Ask Maria to send it again." No form, no input.
- **Used up**: "This link has been used the most times Maria allowed."
- **The key is missing or cut** (the `#` part lost in a message app): "This link is missing its last part. Copy the whole link from the message, including everything after #." Then today's input for pasting, here and only here.
- **Too big for this device** (free space smaller than the file): say so before downloading, with the size.

## 5. The message that carries the link (app side)

The family client found that a bare 60-character link in Messages "looks like spam or a scam". The app's Share should send an editable message with it: "Maria sent you a video with SGit. Tap to watch it: [link]. Only people with this link can open it." The sender name and note typed there go into the card.

## 6. Look

Plain and warm, not technical: system font stack, 17 px body, the poster as the only picture, one accent for the primary button: a darker step of send.sgit.ai's teal, #0B7468 with white text (5.6:1; today's lighter teal gives 4.1:1, under 4.5), and #2FBFAE with near-black text in dark mode. Light and dark from `prefers-color-scheme`. No third-party requests; nothing loaded but the page, the card and, on Watch or Save, the file.

## 7. Accessibility

One `h1` naming the sender and the kind of file; the poster's `alt` is "First frame of [name]"; progress in an `aria-live="polite"` region; buttons 48 px and labelled with what they do ("Watch the video, 310 MB"). Works without the poster for screen-reader users: the name and size carry it.
