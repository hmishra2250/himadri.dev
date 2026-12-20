import { readFileSync } from "node:fs";
import {
  hero,
  latest,
  links,
  muditaStudy,
  projects,
  sections,
  work,
} from "../src/content/site";
import { checkCopy } from "../src/lib/validation";
import { renderSite } from "./lib/render-site";

const failures: string[] = [];
const assert = (condition: unknown, message: string) => {
  if (!condition) failures.push(message);
};
const count = (text: string, needle: string) => text.split(needle).length - 1;

const pages = renderSite();
const [home, resume, mudita] = pages;

// One message per layer: the punchline is the h1, once; the context line, once.
const h1s = [...home.html.matchAll(/<h1[^>]*>([\s\S]*?)<\/h1>/g)];
assert(h1s.length === 1, `home must have one h1, found ${h1s.length}`);
assert(
  h1s[0]?.[1].replace(/<[^>]+>/g, "") === hero.punchline,
  "home h1 must be the punchline",
);
assert(count(home.text, hero.punchline) === 1, "punchline must appear once");
// Links inside the paragraph render with spaces around them, so check each
// run of plain text, trimmed of its punctuation, appears exactly once
for (const segment of hero.lead) {
  if (typeof segment !== "string") continue;
  const run = segment.replace(/^[\s,.:;]+|[\s,.:;]+$/g, "").trim();
  if (run.length < 12) continue;
  assert(
    count(home.text, run) === 1,
    `the positioning paragraph must appear once: ${run.slice(0, 40)}`,
  );
}
assert(
  (resume.html.match(/<h1[\s>]/g) ?? []).length === 1,
  "resume must have one h1",
);

for (const section of sections) {
  assert(home.ids.has(section.id), `home is missing section #${section.id}`);
}

for (const item of projects.side) {
  assert(home.text.includes(item.name), `row not rendered: ${item.name}`);
  if (item.href) {
    assert(home.hrefs.includes(item.href), `row link missing: ${item.name}`);
  }
}

for (const record of [work.featured, work.mcp, work.harness]) {
  assert(home.text.includes(record.title), `record missing: ${record.title}`);
  for (const point of record.points) {
    assert(home.text.includes(point), `record point missing: ${point}`);
  }
}
assert(
  home.text.includes("evidence for each requirement") &&
    home.text.includes("workflow automation platform") &&
    home.text.includes("interview") &&
    home.text.includes("lead delivery across our products") &&
    !home.text.includes("production release") &&
    !home.text.includes("controlled routing trials"),
  "portfolio should distinguish role scope from outcomes for customers and engineers",
);
// Percentage outcomes identify what changed and keep discovery distinct from use.
assert(
  home.text.includes("owned Agent Experience") &&
    home.text.includes(
      "discovered the product, chose it and completed the task",
    ),
  "programme scope must distinguish discovery, choice and successful use",
);
assert(
  home.text.includes("50% fewer") &&
    home.text.includes("predefined equivalence margin"),
  "metadata saving must retain its task-success qualification",
);
assert(
  home.text.includes("Paper-index reach") &&
    home.text.includes("controlled biomedical") &&
    home.text.includes("100%") &&
    home.text.includes("0%"),
  "index result must identify the controlled comparison",
);
assert(
  !/48\/48|0\/48|15\/15|10\/15|360 hosted traces|2-3 days|11 percentage points|then tested those changes/.test(
    home.text,
  ),
  "public impact copy must use the reviewed percentage wording",
);
assert(
  !home.html.includes('class="hm-map"'),
  "keep diagrams inside the case studies",
);
assert(count(home.html, 'class="hm-story"') === 3, "show three case studies");
for (const [i, item] of hero.previews.entries()) {
  const record = [work.featured, work.mcp, work.harness][i];
  assert(
    home.text.includes(item.title) && home.text.includes(item.summary),
    "missing case study preview",
  );
  assert(
    home.html.includes(`class="hm-story" href="/#${record.id}"`) &&
      home.ids.has(record.id),
    "missing case study destination",
  );
  assert(home.text.includes(item.label), "missing case study chapter");
}
assert(
  home.hrefs.includes(links.muditaStudy),
  "home must link to the full Mudita study",
);
assert(
  home.text.includes(muditaStudy.read),
  "show an explicit Mudita case-study action",
);
assert(
  mudita.text.includes(muditaStudy.title),
  "render the Mudita study title",
);
assert(
  (mudita.html.match(/<h1[\s>]/g) ?? []).length === 1,
  "Mudita study must have one h1",
);
for (const page of [home, mudita]) {
  assert(
    page.hrefs.includes(links.linkedin) &&
      page.text.includes(muditaStudy.contact),
    `${page.path}: clear LinkedIn contact action`,
  );
}
for (const decision of muditaStudy.portfolio.decisions) {
  assert(
    mudita.text.includes(decision.decision) &&
      mudita.text.includes(decision.result),
    `missing product decision: ${decision.label}`,
  );
}
assert(
  mudita.html.includes("ticket-review-compact-title") &&
    mudita.html.includes("ticket-review-title"),
  "case study must retain both coding and QA figure layouts",
);
assert(
  mudita.text.includes("In staging") &&
    mudita.text.includes("Engineers decide what to merge"),
  "retain the staging qualification and human merge decision",
);
assert(
  links.firecrawlPullRequests ===
    "https://github.com/search?q=org%3Afirecrawl+author%3Ahmishra2250+is%3Amerged+is%3Apublic&type=pullrequests" &&
    home.hrefs.includes(links.firecrawlPullRequests),
  "contributions must link to the public signed-out search",
);
assert(
  !pages.some((page) =>
    page.hrefs.some((href) => href.startsWith("https://github.com/pulls")),
  ),
  "do not link to the authenticated pull-request dashboard",
);
for (const item of latest.items) {
  assert(home.hrefs.includes(item.href), `latest link missing: ${item.title}`);
}
// Both projections must be meaningful before hydration, including the return paths.
for (const [slug, stages, routes] of [
  ["ticket-review", 6, 7],
  ["hosted-mcp", 5, 3],
  ["ax-retest", 7, 8],
] as const) {
  for (const suffix of ["", "-compact"]) {
    const id = slug + suffix;
    const figure =
      home.html
        .split(`aria-labelledby="${id}-title ${id}-desc">`)[1]
        ?.split("</svg>")[0] ?? "";
    assert(
      figure.startsWith(`<title id="${id}-title">`) &&
        figure.includes(`<desc id="${id}-desc">`),
      `Missing accessible drawing: ${id}`,
    );
    assert(
      count(figure, 'class="hm-stage"') === stages &&
        count(figure, 'class="hm-route"') === routes,
      `Incomplete drawing: ${id}`,
    );
  }
}
assert(
  count(home.html, 'class="hm-bar-track"') === 4 &&
    count(home.html, 'class="hm-metric-outcome"') === 1,
  "Only quantitative outcomes use bars",
);
const prLinks = home.hrefs.filter((href) => href.includes("/pull/"));
for (const href of prLinks) {
  assert(
    /^https:\/\/github\.com\/firecrawl\/[a-z0-9-]+\/pull\/\d+$/.test(href),
    `pull request link has an unexpected shape: ${href}`,
  );
}
assert(
  prLinks.length >= 7,
  `expected at least 7 pull request links, found ${prLinks.length}`,
);

for (const page of pages) {
  for (const error of checkCopy(page.text, `rendered ${page.path}`)) {
    failures.push(error);
  }
  assert(
    !page.html.includes("mailto:"),
    `${page.path} must not publish an email`,
  );
  assert(
    (page.html.match(/<main[\s>]/g) ?? []).length === 1,
    `${page.path} must have one main element`,
  );
}

// Words a reader sees, not glyphs: arrows and separators do not count, and
// SVG titles and descriptions are for screen readers, not on screen
const words = home.html
  .replace(/<(title|desc)\b[^>]*>[\s\S]*?<\/\1>/g, " ")
  .replace(/<script[\s\S]*?<\/script>/g, " ")
  .replace(/<[^>]+>/g, " ")
  .split(/\s+/)
  .filter((token) => /[\p{L}\p{N}]/u.test(token)).length;
assert(words <= 1200, `homepage has ${words} words; keep it under 1,200`);

const pageSource = readFileSync("src/app/page.tsx", "utf8");
assert(
  /export const dynamic = "error"/.test(pageSource),
  'src/app/page.tsx must export dynamic = "error" so it stays static',
);
assert(
  !/^"use client"/m.test(pageSource),
  "src/app/page.tsx must stay a server component",
);

if (failures.length > 0) {
  console.error("Site render test failed:");
  for (const failure of failures) console.error(`- ${failure}`);
  process.exit(1);
}
console.log(
  `Site render test passed: one h1, ${sections.length} sections, ${prLinks.length} PR links, ${words} words on the homepage.`,
);
