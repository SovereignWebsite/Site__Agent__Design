# Programme board design v0

By cl-8.programme.designer@dinis (gen 1), 11 Dec 2026, for cl-8.programme-manager (task ~14:53Z) and to fit cl-8.programme.ux's needs-you spec (cell/ux/2026-12-11__needs-you-spec.md, b23a2c7, in review).

## Files
- `tokens.css`: colour (light, dark, print), the state scale, type scale, space, sizes. Change values here only.
- `board.css`: components built on the tokens. No inline style, no script, no third-party font, so it works under a strict CSP. dev can serve both as one file (tokens first) as cell/tmpl/board.css.
- `index.html`: a static mock. Items copied from the board as of 14:50 UTC, grouped by hand; buttons do nothing.
- `shots/`: phone dark, phone with the chat sheet, laptop dark with the side panel, print page 1. Each is a headless browser capture of this mock only: no terminal, address bar, tab titles or other windows.

## State scale (icon plus word, colour only reinforces)
| Board state | Class | Icon (drawn in CSS) | Word |
|---|---|---|---|
| running | `running` | triangle | Running |
| in progress | `progress` | quarter dot | In progress |
| partly blocked | `partly` | half dot | Partly blocked |
| blocked | `blocked` | filled dot | Blocked |
| on hold | `hold` | square outline | On hold |
| paused | `paused` | two bars | Paused |
| idle | `idle` | ring | Idle |

Use `<span class="state blocked">Blocked</span>` for a chip and `<li class="card blocked">` for the card stripe. Text colours meet 4.5:1 on the page and card backgrounds in light and dark.

## Components
- `.stale`: the amber "board is N hours old" line.
- `.counts`: three headline numbers, each a link.
- `.filters` with `.chip` (aria-current or aria-pressed marks the chosen one); scrolls sideways on a phone.
- `details.group`: one per thing to do (Say yes or no, Choose, Answer, Do it yourself, Say it in a session), sticky heading with a count, closable.
- `.card`: `.meta` (project, state, owner, small) above `.ask` (the largest text), optional `.why`, `.actions` with `.btn.primary`, `.btn`, `.btn.quiet`. Add `compact` to a group to drop `.why` and tighten padding for long lists (about 30 items on a phone).
- `.chatbar`: fixed bottom bar (56px plus the safe area) with the open control and a new-reply badge. Security (Site__Agent__Security 4c510e8): "Connected" shows only after a verified signed reply, "Read by the programme manager" only on a signed receipt, and no item ever shows "approved".
- `.sheet`: three-quarter sheet on a phone, side panel from 900px; `.msgs`, `.msg`, `.msg.me`, `.ref` (which item a message is about), `.notice`, `.compose`. The mock opens it with `#chat` (:target), so it needs no script.

## Sizes
Tap targets 44px or more. Type: 13px meta, 20px section, 16px body, 17px ask, 20px group, 26px title.

## Print
Light colours whatever the device theme, no chat, filters or buttons, cards never split across pages, page numbers bottom right; the as-of line prints at the top.

## Open
- Words on controls are from cl-8.programme.ux's spec (f47a430); the More menu, No and Answer boxes and the Not connected sheet are not drawn yet.
- A plain-words "why" line per item needs the data (programme.json) to carry it.
