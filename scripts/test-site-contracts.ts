import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import nextConfig from "../next.config";
import {
  checkCopy,
  checkHref,
  validateContent,
  validateRoutes,
} from "../src/lib/validation";

const failures: string[] = [];
const assert = (condition: unknown, message: string) => {
  if (!condition) failures.push(message);
};

// Repository contracts.
const config = nextConfig as {
  agentRules?: boolean;
  turbopack?: { root?: string };
};
assert(
  config.turbopack?.root === path.resolve(process.cwd()),
  "next.config.ts must set turbopack.root to the app root",
);
assert(
  config.agentRules === false,
  "next.config.ts must disable generated agentRules so tooling cannot rewrite AGENTS.md",
);
const eslintConfig = readFileSync("eslint.config.mjs", "utf8");
const prettierIgnore = readFileSync(".prettierignore", "utf8").split(/\r?\n/);
for (const ignored of [".claude/**", "design-system/**"]) {
  assert(
    eslintConfig.includes(`"${ignored}"`),
    `ESLint must ignore ${ignored}`,
  );
  assert(prettierIgnore.includes(ignored), `Prettier must ignore ${ignored}`);
}
const resumeFiles = readdirSync("public/resume").sort();
assert(
  JSON.stringify(resumeFiles) ===
    JSON.stringify([
      "Himadri_Mishra_CV.pdf",
      "Himadri_Mishra_Resume.pdf",
      "pages",
    ]),
  `public/resume must hold the one-page resume, the two-page CV and their page images, found ${resumeFiles.join(", ")}`,
);
const pageImages = readdirSync("public/resume/pages").sort();
assert(
  JSON.stringify(pageImages) === JSON.stringify(["resume-1.png"]),
  `public/resume/pages must hold the one-page resume image, found ${pageImages.join(", ")}`,
);

// The real content and routes pass.
const contentErrors = validateContent();
assert(contentErrors.length === 0, `content: ${contentErrors.join(" | ")}`);
const routeErrors = validateRoutes();
assert(routeErrors.length === 0, `routes: ${routeErrors.join(" | ")}`);

// The copy rules catch what they are meant to catch.
const mustFail: Array<[string, string]> = [
  ["I am open to senior and staff roles.", "job-search signal"],
  ["Hire me for your next agent project.", "job-search signal"],
  ["Email himadri.jobhunt@gmail.com", "job-search email"],
  ["Write to mailto:someone@example.com", "public email"],
  ["Built Forge, a Slack-to-PR agent.", "Mudita product name"],
  ["Cut report turnaround from 48-72h to under an hour.", "legacy metric"],
  ["Reduced platform cost by 10x.", "legacy metric"],
  ["Accuracy rose from 93% to 98%.", "legacy metric"],
  [
    "Anonymized engineering summary; underlying work is private.",
    "anonymized caveat",
  ],
  ["AI Product Engineer (Contract)", "contract label"],
  ["Agents \u2014 and tools.", "em dash"],
  ["It's an agent.", "contraction"],
  ["Agent discovery rose from 21% to 100%.", "unsupported figure"],
  ["A tool-naming fix took adoption from 0 to 48.", "unsupported figure"],
  ["Client work is private, so I describe what it does.", "meta note"],
  ["Set in IBM Plex Sans and IBM Plex Mono.", "colophon"],
  ["© 2026 Himadri Mishra", "copyright line"],
  ["Prefer selectable text? Open the PDF.", "format help"],
];
for (const [text, reason] of mustFail) {
  assert(
    checkCopy(text, "fixture").length > 0,
    `copy check missed a ${reason}: ${text}`,
  );
}
const mustPass = [
  "I build agents, the tools they call, and the tests that check both.",
  "Agent discovery rate, 158-run experiment",
  "cut report turnaround from 2-3 days to under an hour.",
];
for (const text of mustPass) {
  assert(
    checkCopy(text, "fixture").length === 0,
    `copy check rejected valid text: ${text}`,
  );
}

assert(
  checkHref("https://github.com/hmishra2250", "fixture").length === 0,
  "https link rejected",
);
assert(checkHref("/#work", "fixture").length === 0, "/#work rejected");
assert(
  checkHref("/#missing", "fixture").length > 0,
  "unknown section accepted",
);
assert(
  checkHref("/case-studies", "fixture").length > 0,
  "retired page accepted",
);
assert(
  checkHref("http://example.com", "fixture").length > 0,
  "plain http accepted",
);

if (failures.length > 0) {
  console.error("Site contract test failed:");
  for (const failure of failures) console.error(`- ${failure}`);
  process.exit(1);
}
console.log(
  `Site contract test passed: repository contracts, content, routes, and ${mustFail.length} copy-rule fixtures.`,
);
