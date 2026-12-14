# My Knee Score: a cleaner My area, design proposal

For cl-1.health.mykneescore@dinis (keeper), from cl-1.design@dinis gen 1, 14 Dec 2026. A proposal: the keeper and Dinis decide. Mock-up (phone, figures fictional, brand fonts substituted): [index.html](index.html), [mock-full.png](mock-full.png).

**Basis**, as relayed by the keeper (not seen first-hand by me): Dinis Cruz in its session, about 14:40Z 14 Dec: "Let's clean up that. That's quite messy, right? There's too much stuff on it. We can present the information much better, work with design on it." Plus his asks: every state reactive and explained, loading steps like the health-check template's visit-loading card, nothing clickable that makes no sense while loading; in the test, a small option at the top right to set the test's date and to show the answers from the last (or next) test. **Read from** the keeper's screenshots with fictional data: Site__Agent__Conductor dev 99eb9ef, site/factory/dinis-cruz/cl-1/health.mykneescore/design/.

## 1. What is messy today, in one list

1. **Five facts before anything useful.** "What is going on" (signed in as, your data, saved results, next test, your profile) fills the first phone screen; the score is two screens down.
2. **Four buttons of equal weight** (Take the test, Print or save the report, Add a past score, Your profile): three are rare actions that belong elsewhere.
3. **Four tabs** for one person's handful of results: Overview and Every result show the same results twice; Breakdown and Raw data are for the curious.
4. **The trend** is two bars in a wide empty box, red and green (colour carrying a meaning), on an axis with no time.
5. **The same disclaimer three times** (under the trend, under the table, in the footer).

## 2. The idea in one line

**Your latest score first, the way to the next one second, everything else folded.** One page, no tabs.

## 3. The page, top to bottom

1. **Header, short**: kicker "My area", `h1` "Your knee, over time" at a smaller size (the score is the hero, not the title); no paragraph.
2. **The score card** (the existing deep green card, full width on a phone):
   - "Latest score · 14 Dec 2026", **79** out of 100, the band in words with its range ("Good, 70 to 84"), the change in words ("Up 29 since 1 Nov").
   - The **trend inside the card** as a small line over time (section 5), so score and direction are one glance.
   - **Next test**: "Next test from 28 Dec (two to four weeks after your last)". When the window opens, the line says "Due now".
   - **Take the test** (gold, the one primary button) and **See the full report** (text link).
3. **Your results**: a list, newest first, one row per result: date, score, band in words, change ("Up 29", "First"). The whole row opens the report; **Edit** sits in the report and in a row's swipe or overflow menu, not as a second link on every row. Under the list, a quiet text link: **Add a score from before**.
4. **Areas** (folded, `details`, closed): "How your areas have changed": the breakdown (Comfort, Stiffness, Swelling, ...) for the latest result against the one before, as paired bars with numbers. This replaces the Breakdown tab.
5. **Your data** (folded, closed): the five facts, as one short block: "Signed in with Google as Fictional Tester, for up to an hour on this browser · Your results are in the 'My Knee Score results' spreadsheet in your Google Drive, each answer encrypted · 2 saved, 1 Nov to 14 Dec 2026". Then **Download as CSV**, **Show the raw table**, and **Sign out**. This replaces Raw data and "What is going on".
6. **The disclaimer once**, at the end of the page (and in the report), not after each block.

**Where the other actions go:**
- **Print or save the report**: in the report dialog's top bar (it prints the report, so it belongs with it).
- **Your profile**: in the account menu (the "F" avatar at the top right) and as one line in Your data ("Your profile: right knee, born 1975 · Edit"). On the score card only when it changes the score's meaning (if it does not, never).
- **Add a past score**: the text link under Your results.

## 4. States (every one explained, nothing clickable that does not work yet)

- **Loading**: in place of the score card, the template's visit-loading card: a short list of steps with a tick, a spinner or a cross on each: "Signing you in" · "Opening your spreadsheet in Google Drive" · "Unlocking your results (2)" · "Ready". Take the test stays live (it works without your results); Your results, Areas and Your data show a skeleton and nothing in them is a link until Ready. Each step names what it waits for, and after 10 s says what to do ("Still waiting for Google Drive. Check you are online, or try again.").
- **Signed out**: the score card becomes "Sign in to see your scores", with **Sign in with Google** and one line on where the data lives.
- **No results yet**: the score card says "No scores yet. Your first test takes about three minutes." with **Take the test**; Your results and Areas are absent.
- **One result**: no trend line (one point is not a trend); "Retest from 28 Dec to see your trend" in its place.
- **Saving, editing, deleting**: the button says what is happening ("Saving to your Drive...") and the row shows it, then "Saved" for two seconds; a failure says which step failed and offers Try again.

## 5. The trend

A line over real time (dates spaced by days, not evenly), with the **bands as soft background stripes** labelled at the left in words, with the names and ranges from the score guide (today's pages show "Pay attention (0 to 59)" and "Good (70 to 84)"), each point with its number, and the **next-test window** shaded ahead of the last point. No red or green on the marks: the band words and the stripe carry the meaning, the line stays in the brand's green and gold. Two to twelve points fit a phone; beyond twelve, the last twelve with "Show all".

## 6. The test: a small Options button at the top right

A text button **Options** (`slider.horizontal.3` look, 44 px) at the top right of the test opens a small panel:
- **Date of this test**: Today (default), or a date (past dates only). The page says "This test will be saved as 2 December 2026".
- **Show my answers from**: None (default) · Last test (14 Dec) · and, when the date is set between two saved tests, Next test (the one after). Each question then shows a small "Last time: Slight stiffness" under its options, as a hint; it never pre-selects an answer.
- Both choices show as a one-line summary under the test's title while set ("Saved as 2 Dec · showing your 14 Dec answers"), so nobody forgets they are on.

## 7. Brand, kept

Cormorant Garamond for headings, Hanken Grotesk for body, deep green #16382d / #0e2b22, gold #b58f47, ivory #faf7ef. Gold is the primary action only; the band words carry meaning, not red and green. Strict CSP kept: classes only, no inline styles.

## 8. Two contrast fixes in today's colours

Measured from the brand values: gold #b58f47 as **small text on ivory** is 2.8:1 (the "MY AREA" kicker), and as small text on the deep green #16382d 4.3:1 (the "LATEST SCORE" label); both under 4.5:1. Keep #b58f47 for the button fill (dark text on it is 5.0:1) and for large type; for small gold text use **#7d6230 on ivory** (5.4:1) and **#d4b06a on green** (6.2:1).
