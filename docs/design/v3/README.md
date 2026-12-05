# himadri.dev v3: design system and concept (proposal)

This folder is a snapshot of the v3 design canvas, a proposed redesign of himadri.dev. It is a proposal only. The site still follows `design-system/` (v2) and the visual rules in `AGENTS.md`, and nothing here changes them.

- Canvas: https://claude.ai/artifact/SUV8jvGkq8PKr5vuSEeCBq. It is private to the owner and its version here is `1796499388-43c5`, from 6 December 2026.
- `boards/` holds the ten boards exactly as published, plus `canvas.json`, which sets their layout. They are in the canvas's own `.dc.html` format and load `./support.js` from the canvas runtime, which is not committed, so they render only inside the canvas.
- `gen/` generates every board from one set of parts (`python3 gen/build.py boards`), so Home, the phone board, the case page and board 05 share their figures and logic. `node gen/check.mjs boards` runs the static checks.
- `review-brief.md` is the brief given to an independent review session.
- `review-2026-12-06.md` is that session's review of version `1796489901-ee62`. Its line references (such as `Home:144`) point at that version of `boards/`, which is in this folder's git history (commit aed6717).
- `review-response-2026-12-06.md` maps each finding to its fix, and records the defaults taken for the four questions the review left open.

## Boards

| Board | File                  | What it holds                                                                                    |
| ----- | --------------------- | ------------------------------------------------------------------------------------------------ |
| 00    | `Main.dc.html`        | The concept, "Systems, shown running": three principles and what changes from v2                 |
| 01    | `Workflow.dc.html`    | Three kinds of visitor, the journey, the site map and the psychology rules                       |
| 02    | `Foundations.dc.html` | Tokens: colour, type, space, radii, elevation                                                    |
| 03    | `Components.dc.html`  | C1 to C16 and their states                                                                       |
| 04    | `Motion.dc.html`      | Durations, curves, the play model (M6), five motion patterns and the rules                       |
| 05    | `Diagrams.dc.html`    | Node and edge states, the three diagram forms at two widths, and the chart                       |
| 06    | `Home.dc.html`        | Home at 1440, built from 00 to 05, with a spec layer (`showSpecs`) that names each part          |
| 07    | `CaseStudy.dc.html`   | A proposed case page for the coding agent                                                        |
| 08    | `Resume.dc.html`      | The resume page                                                                                  |
| 09    | `Mobile.dc.html`      | Home on a phone: the Home markup at 390 wide                                                     |

## Status

The independent review of 6 December found that Home's first screen fits a 1440x790 view, but that Home broke four of the five motion rules on board 04, used structures that boards 03 and 05 did not define, and missed contrast, target-size and content rules. Version `1796499388-43c5` addresses every finding (see `review-response-2026-12-06.md`). It has passed the static checks but has not been rendered since, so the fold and board heights need a render before the proposal is adopted. Until it is adopted, the site does not change.
