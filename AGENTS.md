# AGENTS.md for himadri.dev

## Repository purpose

This repository contains himadri.dev, the personal site of Himadri Mishra: one homepage that shows what he works on now and what he did before, with a link for every claim, plus the resume.

## Technical stack

- Framework: Next.js App Router, statically prerendered
- Language: TypeScript
- UI: React server components
- Styling: the himadri.dev Design System v3 in `design-system/v3/`, imported by `src/styles/globals.css` on top of Tailwind CSS v4 preflight; React components in `src/components/ds/`
- Fonts: Geist and Geist Mono through `next/font/google`
- Content model: typed modules under `src/content/`
- Route authority: `src/lib/routes.ts`
- Validation: local TypeScript scripts under `scripts/`
- Resume assets: `public/resume/Himadri_Mishra_Resume.pdf` (one-page resume, the default download) and `public/resume/Himadri_Mishra_CV.pdf` (two-page CV, the complete record). Both are built in the `resume` repository; proof locators point at the CV. `/resume` shows the one-page resume (`DocumentPages`, page images in `public/resume/pages/`) with a primary download and a quiet link to the CV, rendered from the PDFs with `pdftoppm -png -scale-to-x 2000 -scale-to-y -1`; regenerate them whenever a PDF changes.

## Source files to read first

1. `docs/plans/portfolio-one-page-2026-10.md`
2. `src/content/site.ts`
3. `src/content/proof.ts`
4. `src/lib/routes.ts`
5. `src/lib/validation.ts`
6. `design-system/v3/readme.md`

## Route model

Public routes:

- `/`
- `/resume`

Every other path from earlier versions is retired in `src/lib/routes.ts` and redirects permanently to the selected work section (`/#work`) or to `/`. There are no API routes.

## Route rules

- `src/lib/routes.ts` is the route manifest authority.
- `src/app/sitemap.ts` derives public URLs from the manifest.
- `src/app/robots.ts` must not block public routes.
- The header renders manifest nav routes; today that is only `/resume`.
- A retired route must have no `page.tsx` and must redirect to an enabled page.
- Do not publish empty routes, placeholder pages, or coming soon links.
- Run `npm run validate:routes` and `npm run test:routes-smoke` after route, nav, sitemap, robots, or redirect changes.

## Content and proof model

- Everything the site says lives in `src/content/site.ts`, in reading order.
- To add a side project, add a one-liner at the top of `projects.side`. Leave out `href` while the repository is private; the row then renders as plain text. Talkies, laptop-powersave and cctv-edge went public on 2026-10-12.
- Lead with impact, as before-and-after percentages where a measurement exists. Not everything needs a number: describe a system by what it does and what it led to. Do not lead with pull request, commit or fix counts. Keep figures at body size in the text, never as large display numbers; only titles are set large.
- Every company-specific statement and every number references a claim in `src/content/proof.ts` through a `proof` id. Claims must be approved and public, and sourced from the current resume, a public URL, or a `work-record` (the owner's description of private work by what it does). A `work-record` claim is the owner's own account and stands on its own; it may not carry figures, so every number needs the resume or a public source. Never name private repositories in a source.
- Merged pull requests and public repositories are their own proof: link them.
- Identity fields for metadata and structured data live in `src/content/profile.ts`.

## Messaging rules

`src/lib/validation.ts` enforces these, and `npm run validate:content` fails when they break.

- One message per layer: the punchline is the only h1 and appears once; the positioning paragraph appears once.
- Present tense for Mudita Studios and Agent Experience; "Previously" or "Before that" only for Firecrawl.
- Write titles and descriptions the way `~/humanize.md` asks: say what the thing does in plain words, no slogans, no lead-in labels for rhythm, no corporate phrasing; results as sentences. Contractions stay out because the validator rejects them.
- No public job-search signal: no "open to", "hire me", or job-search email.
- No public email address.
- No Mudita Studios product names; describe what the work does.
- No retired metrics (48-72h, 10x, 93% to 98%). Knit reads "2-3 days to under an hour".
- No "(Contract)" labels and no meta notes about the page ("client work is private", "not public", "a few highlights") or the site (a colophon, a copyright line, help text about file formats). Describe the work and its impact; leave out what is hidden.

## Design system

- `design-system/v3/` is the himadri.dev Design System v3 and the single source for the site's look: `tokens.css`, `components.css` and `readme.md`. It was designed on the claude.ai Design canvas; the boards, their generator and the review live in `docs/design/v3` (regenerate with `python3 gen/build.py boards` and check with `node gen/check.mjs boards` from that folder). Read `design-system/v3/readme.md` before any UI change.
- `src/styles/globals.css` imports `design-system/v3/tokens.css` and `components.css`. Do not copy design-system CSS into `src/`. v2 (`design-system/tokens`, `components`, `ui_kits`) is kept as a record and is not imported.
- Build pages from the typed components in `src/components/ds/`: `Status`, `Chip`, `Chips`, `ArrowLink`, `Section`, `SectionHead`, `LinkRow`, `EvidenceRow`, `PathMark`, `FigurePlayer`, `FlowForm`, `LoopForm`, `BeforeAfterForm`, `BeforeAfterChart`, `MeasuresChart`, `PathMap`, `Background` and `DocumentPages`. They emit only documented `hm-*` classes. Inline styles are for diagram geometry and CSS variables only. To add a pattern, add its CSS to `components.css`, a component here, and a row to the v3 readme.
- Visual rules: pearl page, graphite text, one cobalt accent for action and the active step; amber only for "before", green only for merged pull requests and a running figure. Geist for text, Geist Mono for labels, dates, figures and step names. One 1200px column on one left edge. Radii from the tokens (2, 4, 6, 8, 12); one hover elevation (`--elev-hover`) for cards and tiles; no gradients; light only.
- Motion: only transform, opacity and colour animate. Figures rest with every step lit. FIG. 1 to 3 play once when 60% in view, then rest; the hero's FIG. 0, the path map, is the only loop (one mark every 3 seconds, then a beat at rest) and pauses on hover, focus, under half in view, a hidden tab and its own button. Under reduced motion nothing moves on its own. The three map marks are the only entrance animation.
- Each section opens with its mono index and label, then its h2; rows are separated by hairlines.
- The header carries the HM mark (home), anchors to Work, Background and Writing, and the quiet Resume button. There are no icons; the profile links live in the closing block.
- The first screen (the statement, the identity row, FIG. 0 and its three marks) must fit a 1440x790 view, a 13-inch laptop with browser chrome; check with a screenshot at that size after changing the hero.
- The hero (boards 06 and 09): the statement as h1; one row with the identity and portrait, one line of context and one button to the work; then FIG. 0, the path map of an agent's path with each system pinned where it sits, and its three marks, which link to the records. Sections: 01 Work (three records, each opening with the map in miniature and titled by its part: the agent, the tools, the tests; text 4 columns, figure 8, the middle one flipped, charts in the text column), 02 Before agents (a timeline to scale and four capability tiles), 03 Writing (Agent Experience guides), 04 On the side, then the closing block. Nothing sits behind an accordion.
- Diagrams: draw a system from its code, not from memory: every node and arrow must match how it works, and every word lives in `src/content/site.ts`. FIG. 0 is a generic path that places the three systems; it must not suggest they call each other.
- The homepage stays at 1,200 words or fewer (`npm run test:privacy-contract` counts them).

## Confidentiality constraints

Do not publish:

- customer names, raw customer data, or survey datasets
- proprietary prompts or internal evaluation rubrics
- non-public or internal dashboard screenshots
- exact internal cost figures or private deck outputs
- internal code or private repository names
- secrets, tokens, keys, endpoints, or infrastructure identifiers
- direct production traces

`npm run validate:confidentiality` scans site content for private identifiers, local paths, secrets, and currency amounts, and scans authored files for em dashes.

## Analytics gates

- The only analytics provider is Google Analytics 4.
- Analytics stays disabled unless `ENABLE_ANALYTICS=1`, `NEXT_PUBLIC_ANALYTICS_PROVIDER=google_analytics`, and `NEXT_PUBLIC_GA_MEASUREMENT_ID` are set.
- Use `trackPortfolioEvent` from `src/lib/analytics.ts` for coarse events only.
- Do not send names, emails, IP-derived identity, private content, or confidential content as event parameters.
- Do not add Sentry, session replay, error tracking SDKs, or other observability vendors.

## Environment files

- Commit `.env.example` as the template.
- Keep `.env.local` ignored and uncommitted.
- Do not commit filled secrets.
- Add new environment keys to `.env.example` with empty or safe default values.

## Verification commands

Run the smallest relevant checks while editing, then run the full suite before claiming completion.

```bash
npm run typecheck
npm run lint
npm run test:privacy-contract
npm run format:check
npm run validate:content
npm run validate:routes
npm run validate:seo
npm run validate:confidentiality
npm run validate:structured-data
npm run build
npm run test:links
npm run test:routes-smoke
npm run verify
npm audit --audit-level=moderate
```

`npm run test:design:http` checks a running server (set `CHECK_BASE_URL`, default `http://127.0.0.1:3010`).

## Dependency policy

- Keep the app on the existing Next.js, React, TypeScript, Tailwind, ESLint, Prettier, and TSX stack unless a plan explicitly approves a dependency.
- Do not add vector, RAG, graph, editor, analytics, or error tracking dependencies without an approved plan.
- Prefer local scripts and existing platform APIs before adding packages.

## Writing style for repository content

- Do not use em dashes in authored content.
- Use commas, colons, semicolons, parentheses, or simple hyphens instead.
- Keep content specific, evidence-backed, and technical.
- Avoid vague claims that are not backed by a proof claim or a public link.
