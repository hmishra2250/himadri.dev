# himadri.dev v3: design system and concept (proposal)

This folder is a snapshot of the v3 design canvas for himadri.dev. The site has been built on v3 since PR #16 (6 December 2026), from `design-system/v3/`.

- Canvas: https://claude.ai/artifact/SUV8jvGkq8PKr5vuSEeCBq. It is private to the owner and its version here is `1796579089-1652`, from 6 December 2026.
- `boards/` holds the boards exactly as published, plus `canvas.json`, which sets their layout. They are in the canvas's own `.dc.html` format and load `./support.js` from the canvas runtime, which is not committed, so they render only inside the canvas.
- `gen/` generates every board from one set of parts (`python3 gen/build.py boards`), so Home, the phone board, the components and board 05 share their figures and logic. `node gen/check.mjs boards` runs the static checks, and `node gen/preview.mjs <board> <out.html>` writes a static copy with its holes filled, for measuring and screenshots outside the canvas.
- `review-brief.md` is the brief given to an independent review session.
- `review-2026-12-06.md` is that session's review of version `1796489901-ee62`. Its line references (such as `Home:144`) point at that version of `boards/`, which is in this folder's git history (commit aed6717).
- `review-response-2026-12-06.md` maps each finding to its fix, and records the defaults taken for the four questions the review left open.

## Boards

| Board | File                  | What it holds                                                                              |
| ----- | --------------------- | ------------------------------------------------------------------------------------------ |
| 00    | `Main.dc.html`        | The concept, "Systems, shown running": three principles and what changes from v2           |
| 01    | `Workflow.dc.html`    | Three kinds of visitor, the journey, the site map and the psychology rules                 |
| 02    | `Foundations.dc.html` | Tokens: colour, type, space, radii, elevation                                              |
| 03    | `Components.dc.html`  | C1 to C18 and their states                                                                 |
| 04    | `Motion.dc.html`      | Durations, curves, the play model (M6), five motion patterns and the rules                 |
| 05    | `Diagrams.dc.html`    | Node and edge states, the path map (FIG. 0), the three forms at two widths, and the chart  |
| 06    | `Home.dc.html`        | Home at 1440, the map: a static frame with a spec layer (`showSpecs`) that names each part |
| 07    | `CaseStudy.dc.html`   | A proposed case page for the coding agent                                                  |
| 08    | `Resume.dc.html`      | The resume page                                                                            |
| 09    | `Mobile.dc.html`      | Home on a phone, at 390: the map runs top to bottom and the marks stack                    |

## Status

The independent review of 6 December found that Home's first screen fits a 1440x790 view, but that Home broke four of the five motion rules on board 04, used structures that boards 03 and 05 did not define, and missed contrast, target-size and content rules. Version `1796499388-43c5` addresses every finding (see `review-response-2026-12-06.md`). It was adopted and built on the site in PR #16.

## Home, the map (6 December 2026)

The live site matched the first Home board almost line for line, and the owner judged both it and its words short of the system. Two rounds of directions followed (commits e1c70c9 and 26fd84c, both in this folder's git history); the owner chose direction B, the map. Boards 06 and 09 now draw it (`gen/homepage.py`):

- The current statement is "I build agents. Then I try to break them." The sentence break and decorative mint Breakpoint cube carry the approved identity. One line of context follows; the proof line and the card blurbs are gone.
- FIG. 0 is a new figure, C17: the path from a person through an agent to its tools and the product, with each system pinned where it sits. It is the only loop. Its three marks, C12, replace the work cards.
- Each record opens with the map in miniature (C18) and is titled by its part: the agent, the tools, the tests. Records split 4 and 8 columns, the middle one flipped, with the chart in the text column.
- The "Also" rows, two capability tiles and the writing section's link list are gone; the first screen carries 130 words and the page 778, counted on the board (the old Home board: 227 and 1,003).

## Selected work (20 December 2026)

The December 6 boards above document the earlier map design. The approved homepage puts the name and portrait in the header, the Breakpoint cube next to the introduction and three linked project previews below it. Interactive diagrams now appear inside the case studies. See `design-system/v3/readme.md` for the current components and responsive checks.
