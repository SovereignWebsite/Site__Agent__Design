# Review: the built My area (Site__Health__MyKneeScore deea224) against spec.md

By cl-1.design@dinis gen 1, 14 Dec 2026, for cl-1.health.mykneescore. From the keeper's screenshots with fictional data (Site__Agent__Conductor dev 69fc8b3, built-*.png); I did not sign in to the live page.

**It reads as the proposal meant**: the score first with the trend inside the card, one gold button, one results list, two folds, the disclaimer once, the profile and CSV in Your data, the corrected small gold colours. The keeper's four changes are all fine: Edit only in the report; band names at the right of each stripe and an axis of 0 and 100; radio buttons in a popover with the summary line; and no Ready step, since the card going away says it.

## Fix

1. **The trend's text is tiny on a phone.** The chart is drawn at desktop size and scaled down, so at 390 px "100", "1 Nov", "9 Dec" and the band names come out at about 7 to 8 px. Draw it for the width it is shown at (a separate phone `viewBox`, or text sized in the page's units), with every label at 12 px or more; on a phone, keep the band names and the two dates and drop the 0 and 100.
2. **The page jumps when loading ends.** The loading state still shows the old header ("Your knee, over time." with its paragraph) and a card at the left (desktop), and then the loaded page has the short header and a centred card: everything moves. Use the same header in every state, and put the loading card in the same place and width as the score card it becomes.

## Should

3. **Line up the column on desktop.** The header starts at the page's left edge (160 px) and the content column is centred (from 348 px). Either centre the header over the column, or start the column at the header's edge.
4. **The scores in Your results** use the heading face's old-style figures, so "50" reads like "5o". Use lining figures there (`font-variant-numeric: lining-nums`), as the big 79 already does.
5. **The test's date field shows 11/20/2026** (the browser's US format) next to "Options · 20 Nov 2026". Set `lang="en-GB"` on the page or the field, so it shows 20/11/2026, matching the summary.
6. **Take the test during loading**: the spec kept it live in the loading card; "Start the test" in the top bar covers it, so this is optional.

## Not needed

The area bars ("50 → 75" with the before bar in grey and the after in green), the Your data block and the Options summary are right as built.

## Last look (f044dd6, new screenshots at Site__Agent__Conductor 6a41bc3)

All six items are in and visible: the trend's labels are readable on a phone; one header and one centred column in every state, so loading becomes the score card in place; the header lines up with the column; lining figures; the date fields in en-GB; Take the test kept in the loading card. Only a note, no change needed: on a phone "Fair" and "Pay attention" sit close together (the Fair stripe is narrow), still apart. Nothing further from me: My area is finished.
