# himadri.dev v3: design system and concept (proposal)

This folder is a snapshot of the v3 design canvas, a proposed redesign of himadri.dev. It is a proposal only. The site still follows `design-system/` (v2) and the visual rules in `AGENTS.md`, and nothing here changes them.

- Canvas: https://claude.ai/artifact/SUV8jvGkq8PKr5vuSEeCBq. It is private to the owner and its version here is `1796489901-ee62`, from 5 December 2026.
- `boards/` holds the ten boards exactly as published, plus `canvas.json`, which sets their layout. They are in the canvas's own `.dc.html` format and load `./support.js` from the canvas runtime, which is not committed, so they render only inside the canvas.
- `review-brief.md` is the brief given to an independent review session.
- `review-2026-12-06.md` is that session's review of this version. Its line references (such as `Home:144`) point at the files in `boards/`.

## Boards

| Board | File                  | What it holds                                                                                    |
| ----- | --------------------- | ------------------------------------------------------------------------------------------------ |
| 00    | `Main.dc.html`        | The concept, "Systems, shown running": three principles and what changes from v2                 |
| 01    | `Workflow.dc.html`    | Three kinds of visitor, the journey, the site map and the psychology rules                       |
| 02    | `Foundations.dc.html` | Tokens: colour, type, space, radii, elevation                                                    |
| 03    | `Components.dc.html`  | C1 to C12 and their states                                                                       |
| 04    | `Motion.dc.html`      | Durations, curves, five motion patterns and the rules                                            |
| 05    | `Diagrams.dc.html`    | The diagram language, with the coding agent as an interactive stepper                            |
| 06    | `Home.dc.html`        | Home at 1440, built from 00 to 05, with a spec layer (`showSpecs`) that names each part          |
| 07    | `CaseStudy.dc.html`   | A proposed case page for the coding agent                                                        |
| 08    | `Resume.dc.html`      | The resume page                                                                                  |
| 09    | `Mobile.dc.html`      | Home on a phone, 390 wide                                                                        |

## Status

The review found that Home's first screen fits a 1440x790 view, but that Home breaks four of the five motion rules on board 04 and uses structures (the work record, the chart, the timeline and two of the three figure forms) that boards 03 and 05 do not define. It also lists contrast, target-size and content fixes. Boards 07 to 09 come from an earlier pass and have drifted from the system. The next version addresses the review; until it is adopted, the site does not change.
