# Review brief: himadri.dev v3 design canvas

Review only. Do not edit, republish or comment on the artifact. Report findings back in this chat.

## What it is
A claude.ai Design canvas (an artifact) that proposes a full redesign of himadri.dev. It is the personal site of an AI product engineer: AI products at Mudita Studios now, Firecrawl before that, production ML since 2018. It has ten boards:

- 00 Concept (Main.dc.html)
- 01 Workflow, IA and psychology (Workflow.dc.html)
- 02 Foundations: tokens (Foundations.dc.html)
- 03 Components and states, C1 to C12 (Components.dc.html)
- 04 Motion system (Motion.dc.html)
- 05 Diagram language (Diagrams.dc.html)
- 06 Screen: Home (Home.dc.html)
- 07 Screen: Case study, proposed (CaseStudy.dc.html)
- 08 Screen: Resume (Resume.dc.html)
- 09 Screen: Home on a phone, 390px (Mobile.dc.html)

Boards 00 to 05 are the system. Boards 06 to 09 are screens and must be built only from that system.

- Canvas: https://claude.ai/artifact/SUV8jvGkq8PKr5vuSEeCBq (slug ce4ae2da-440b-408c-89f9-6adf285e58b8, live version 1796489901-ee62).
- To read the files, use the claude-artifacts MCP `read_file` with the slug and the path `project/<Board>.dc.html`. Also read `project/canvas.json`.
- A snapshot of this version is in `docs/design/v3/boards/` in the repo.
- The source of content truth is the himadri.dev repo. Read AGENTS.md, src/content/site.ts, src/content/proof.ts and design-system/readme.md.

## What the owner asked for
- World-class design grounded in UI/UX principles and psychology.
- Great colour, visuals, diagrams and charts, with real animation and transitions.
- One clear CTA and an easy flow, without too many options. "Simple but surgical."

Two earlier Home attempts failed:
1. The first sat on top of the production layout.
2. The second was redone from scratch but dropped the canvas's own system: it added new colours, blur, mint and amber.

The current Home (06) is a third rebuild that should use only boards 00 to 05. The main questions are whether it does that, and whether it is world class.

## Intentional departures (do not flag these as bugs)
- The v3 proposal deliberately breaks the repo's current visual rules in AGENTS.md: IBM Plex, square corners, no shadows, no entrance animation, one 1080px column.
- The proposal itself is Geist, 6/12 radii, a hover elevation, motion and a 1200px grid. Judge visuals against boards 00 to 05, not AGENTS.md.
- The content and messaging rules in AGENTS.md still apply in full.

## What to review, in priority order

### 1. System fidelity
Check Home (06) first, then Mobile (09), Resume (08) and Case study (07).
- Every hex, radius, spacing value, font size, shadow, duration and easing must trace to 02, 04 or 05. List each value that does not, with its board and the token it should be.
- Every block should be a documented component (C1 to C12) or a diagram form from 05. List anything one-off.
- Check that 03, 04 and 05 document everything the screens use, such as C11 (the toggle), C12 (the work card as a tab) and the dark node states.

### 2. Motion, against board 04's own rules
- The rules: one autoplay per screen; pause on hover, on focus and off-screen; every figure has controls; only transform, opacity and colour animate; reduced motion is handled.
- Check these figures against those rules and against WCAG 2.2.2 (Pause, Stop, Hide):
  - FIG. 0 in the hero
  - FIG. 1
  - FIG. 2, which flips on its own
  - FIG. 3, the loop

### 3. Content truth, against the repo rules
The rules:
- Every number and every company claim needs an approved claim in src/content/proof.ts, or a public link.
- No em dashes, no contractions, no public email, no job-search signal, no Mudita product names.
- No retired metrics (48-72h, 10x, 93% to 98%).
- Present tense for Mudita Studios and Agent Experience; "Previously" only for Firecrawl.
- Knit reads "2-3 days to under an hour".

Check each of these:
- **Figures:** half the tool-metadata tokens; task success the same; 48/48, 0/48, 15/15, 10/15; 40 findings; 50 checks; 43 tokens per second; 128K context.
- **Dates:** May 2026, July 2026, May to September 2026, and the three guide dates.
- **Credentials:** UC Berkeley under Professor Dawn Song; SN Bose Scholar.
- **Claim:** "Firecrawl's Claude and Codex connectors run on it".
- **Links:** firecrawl-mcp-server #308, #340, #240 and #365; firecrawl-docs #1158; skills #10.

### 4. UX and psychology
- The first screen at 1440x790. A fold line is drawn at 790px: do the intro and the three work cards fit above it?
- One primary action per screen.
- Hick's law on the hero: count the choices.
- Does Home follow the journey on board 01, in order: land, scan, watch it run, verify, go further?
- Peak and end.
- Can a visitor read what each figure says in under 5 seconds?
- Is the hero figure, with work cards that also act as its tabs, easy to understand, or too clever?

### 5. Accessibility
- **Contrast** for every text and background pair, especially:
  - #8FA1AB and #5F717B on #0E1A21
  - #56646C on #F6F7F8
  - white on #2855D8
  - #0E1A21 on #4C7DFF
- **Targets:** 44px minimum.
- **Focus:** visible on every control.
- **ARIA:** on the toggle and the step bars.
- **Keyboard:** can it reach everything that hover does?

### 6. Consistency across screens
- Compare Home, Mobile, Case study and Resume: CTA wording, status labels, the closing block and figure numbering.
- Mobile, Resume and Case study come from an earlier pass and are expected to drift. Say how far.

### 7. DC format and logic bugs in the `class Component` scripts
Look for:
- state that can get stuck
- transitions that run backwards
- intervals that are never cleared
- holes that are not dotted paths
- events the format may not support (onFocus, onMouseLeave)

## Already suspected (confirm or refute each, then keep looking)
- The hero FIG. 0 pauses only on mouse hover. It has no visible control, does not pause on focus or off-screen, and does nothing for reduced motion.
- FIG. 1, FIG. 2 and FIG. 3 also autoplay.
- The Range timeline's year labels (2013, 2018, 2023, 2026) use justify-between, so they do not line up with the segment boundaries.
- When the hero moves on to the next system, the previous card's progress bar animates back to 0 over one second.
- Mobile drifts from Home and from the system:
  - It uses radii of 10, 14 and 16, off-grid gaps and a timeline in several greys.
  - It labels the MCP server "PREVIOUSLY" where Home says "SHIPPED".
  - Its CTA reads "See how they work" where Home reads "See the three systems".
- Nothing has been rendered. Every height and the fold are estimates.
- Case study (07) proposes /work/* routes that the current route model in AGENTS.md does not allow. That is a decision for the owner, not a bug.

## How to report
Rank the findings from most severe to least. For each one, give:
- the board and element, or the file and line
- what is wrong
- why it matters: cite the board rule, repo rule, WCAG criterion or principle
- the exact fix: the token, value or wording to use

Sort them into four groups:
- A: breaks the system
- B: breaks content or proof rules
- C: UX, psychology or accessibility
- D: code bugs

End with a three-sentence verdict on Home: is it built from the system, is it world class, and which three changes would improve it most?

If you can render the canvas, screenshot Home at 1440x790 and the phone board at 390 wide, and report what you see. If you could not render it, say so plainly.
