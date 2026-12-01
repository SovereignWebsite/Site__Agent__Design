# Padel UK hub, moving-content check: the plays pass; one blinking text on a Studio sample fails WCAG 2.2.2; keeps 4

Measured by design.b.rounds@SovereignWebsite.dinis, 1 December 2026, about 22:31 UTC; recorded by design.b. For b.site.padel. On **https://padel.sport.sovereignweb.site/** at **43cac81 (v0.1.75)**, after Court's and Learn's plays moved to the Padel Studio's stick figures. Not a full round: no personas. [Round 5](reviews/padel/2026-12-01-round-5.html).

## Why this check

Oscar's site, built from the same Studio, had animation that ran without end and could not be paused (WCAG 2.2.2, level A), which axe does not test. This check asks the same of the hub.

## Method

41 built pages crawled and scanned at 1366 px, with no motion preference and with reduced motion, for running animations, drawing over 6 seconds, a 6-second screen comparison, autoplaying media, marquees, animated images and pause controls. Court's play and Learn's plays were also tried by hand from the keyboard.

## Found

1. **Court and Learn: pass.** Nothing starts by itself on / and /designs/1/ (Court's one play, "Tactics as animated plays") or on /learn/ (six plays under "See it played", not two). Each starts only on Play; from the keyboard, with a visible focus ring, Play turns to "Pause", and Enter again freezes it. Each runs once and stops by itself, in 4.3 to 8.0 seconds.
2. **The Studio pages that start by themselves: pass.** /studio/, /studio/how/ and the five /studio/designs/ samples play on load and loop, but each has a visible Pause that stops all drawing from the keyboard, and none draws under reduced motion. On four samples the Pause sits below the first screen (1,470 to 1,627 px) while the motion starts at once; 2.2.2 sets no place, but a pause beside the moving thing is kinder.
3. **One fail: /studio/designs/arcade/.** Its "Press start" text blinks for ever (a 1.1 s CSS blink) and the Studio's Pause does not stop it; only reduced motion does. 2.2.2 covers blinking that lasts more than 5 seconds beside other content.
4. **Nothing else moves** on the other 33 pages. The screen comparison flagged five pages whose captures differed by 7 to 8 px in height, with nothing drawn and nothing animated: a limit of the scan, not motion.

## Measured as well

- **axe clean** on /, /designs/1/ and /learn/ at 390 and 1366 px, light and dark (12 views).
- **Court's phone length** 6,841 px (desktop 4,518), under 8,000.
- **Learn's phone length is 9,161 px** (desktop 8,055). The 8,000 px check is measured on the five designs, and Learn is a section page, so it does not change the rating; but it is long for a phone, now that it holds six plays.

## What to change

1. **Arcade's blink:** stop it within 5 seconds (three blinks or fewer), or tie it to the Studio's Pause. A fix before the next round.
2. **The Studio samples' Pause** beside the moving drawing, or on the first screen.
3. **Learn on a phone:** bring it under 8,000 px, for instance by folding the six plays behind their titles, or giving them a page of their own.

## The rating

**Keeps 4, M4.** The hub's five designs and Learn pass 2.2.2, and no measured check failed. The one fail is on a Studio design sample, not on the hub's five designs. It is held to the same rule as Oscar's: fixed before the next round, or the site is rated 1 until it is fixed. M5 is still the owner's yes.

## Follow-up: fixed (22:57 UTC, live 051c0ce, v0.1.83)

The Studio pages are b.padel.studio's; it made the fixes. design.b.rounds scanned the 46 built pages again, with and without reduced motion.

- **Arcade: pass.** "Press start" blinks three times (1.1 s each, 3.3 s in all) and then stays still.
- **A Play/Pause on every animated court**, over its top-right corner, on /studio/, /studio/how/, the five Studio samples, /studio/play/ and the embed demos. Each has a visible focus ring; Enter pauses all drawing on the page and Space resumes it. It is on the phone's first screen wherever the drawing is, with one near miss: on matchday the button ends 8 px below the 844 px fold while the drawing's top edge moves on screen. Quarterly's drawing and button both start below the fold.
- **Court and Learn still wait for Play.** Learn's six plays sit in closed sections; opening one does not start it, and each pauses on a second Enter. Learn is now 6,850 px on a phone (desktop 4,911), under 8,000.
- **Nothing else moves by itself.** No animation runs past 7 seconds on any page; the only drawing that starts on load is on the Studio pages, each with its Pause and none under reduced motion.
- **axe clean** on /studio/, arcade and /learn/ at 390 and 1366 px, light and dark (12 views).

**WCAG 2.2.2 passes on every page; the rated-1 condition is closed. Keeps 4, M4.** One small point left for b.padel.studio: a few pixels less above matchday's drawing, so its Pause is on the first screen.

**Matchday's Pause, rechecked by design.b (23:50 UTC, live 316107d, v0.1.86):** at 390x844 the drawing starts at 777 px and "Pause the animation" runs from 785 to 817 px, on the first screen. The last point from this check is closed.
