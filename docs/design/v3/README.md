# himadri.dev v3: design system and concept (proposal)

This folder is a snapshot of the v3 design canvas for himadri.dev. The site has been built on v3 since PR #16 (6 December 2026), from `design-system/v3/`.

- Canvas: https://claude.ai/artifact/SUV8jvGkq8PKr5vuSEeCBq. It is private to the owner and its version here is `1796569728-7fdd`, from 6 December 2026.
- `boards/` holds the boards exactly as published, plus `canvas.json`, which sets their layout. They are in the canvas's own `.dc.html` format and load `./support.js` from the canvas runtime, which is not committed, so they render only inside the canvas.
- `gen/` generates every board from one set of parts (`python3 gen/build.py boards`), so the direction boards, the case page and board 05 share their figures and logic. `node gen/check.mjs boards` runs the static checks, and `node gen/preview.mjs <board> <out.html>` writes a static copy with its holes filled, for measuring and screenshots outside the canvas.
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
| 07    | `CaseStudy.dc.html`   | A proposed case page for the coding agent                                                        |
| 08    | `Resume.dc.html`      | The resume page                                                                                  |
| 10    | `Directions.dc.html`  | Home from scratch: why today's words hurt the page, and three directions compared                |
| 10A   | `DirectionA.dc.html`  | Direction A, the index: a typographic first screen, figures as full-width plates                 |
| 10B   | `DirectionB.dc.html`  | Direction B, the map: a new FIG. 0 of an agent's path; chapters zoom into its marks (recommended) |
| 10C   | `DirectionC.dc.html`  | Direction C, one screen each: the page paced as six screens                                       |

## Status

The independent review of 6 December found that Home's first screen fits a 1440x790 view, but that Home broke four of the five motion rules on board 04, used structures that boards 03 and 05 did not define, and missed contrast, target-size and content rules. Version `1796499388-43c5` addresses every finding (see `review-response-2026-12-06.md`). It was adopted and built on the site in PR #16.

## Home from scratch (6 December 2026)

The live site matched the Home board (06) almost line for line, and the owner judged both it and its words short of the system. A first rethink (three options, commit e1c70c9) was set aside with the shipped Home: boards 06 and 09 and those options are no longer on the canvas, and stay in this folder's git history. Boards 10 to 10C start again from the words: each first screen says one thing once, and every direction is counted the same way (`gen/directions.py`). The chosen direction gets a Home board and a phone board, then the site.
