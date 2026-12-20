/**
 * Approved sources for every company-specific statement and number on the site.
 * Content in ./site.ts references these by id; scripts/validate-content.ts fails
 * the build when a reference is missing, unapproved or not public.
 *
 * Source types:
 * - resume: the published resume PDF
 * - public-profile: a public page or pull request (an https URL)
 * - work-record: the owner's description of private work, by what it does.
 *   It may not carry figures; every number needs a resume or public source.
 * Resume locators point at the two-page CV (public/resume/Himadri_Mishra_CV.pdf).
 */

export type SourceType = "resume" | "public-profile" | "work-record";

export type ConfidentialityLevel = "public" | "private-do-not-publish";

export type ProofClaim = {
  id: string;
  claim: string;
  sourcePath: string;
  sourceLocator: string;
  sourceType: SourceType;
  confidentialityLevel: ConfidentialityLevel;
  approvedForPublicUse: boolean;
};

/** The two-page CV is the complete record; the one-page resume carries a subset of it. */
const resume = "public/resume/Himadri_Mishra_CV.pdf";

export const proofClaims = [
  {
    id: "mudita-runtime-boundary",
    claim:
      "The workflow runtime supports multiple sandbox providers. In staging, it called a model without exposing the API key to sandboxed code.",
    sourcePath:
      "Mudita Studios, owner-approved public experience entry, December 2026",
    sourceLocator:
      "LinkedIn experience, workflow platform and staging credential boundary",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-report-sharing",
    claim:
      "Analysts can trace business diagnostics findings to documents and connected data, then share signed reports with company details hidden.",
    sourcePath:
      "Mudita Studios, owner-approved public experience entry, December 2026",
    sourceLocator:
      "LinkedIn experience, business diagnostics and report sharing",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-index-scope",
    claim:
      "In a separate test on unrelated tasks, agents called the paper index 0% of the time. This measures paper-index calls within the tested tasks.",
    sourcePath: "https://github.com/firecrawl/skills/pull/10",
    sourceLocator: "Out-of-scope task comparison, paper-index tool calls",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },

  {
    id: "mudita-workflow-leadership",
    claim:
      "Designed how engineers and agents share development and QA work and revised the rules for handing work back to people.",
    sourcePath: "Mudita Studios engineering and operations work, 2026",
    sourceLocator:
      "Reviewed work record, agent workflows and technical delivery",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-spend-reconciliation",
    claim:
      "Built provider-spend reconciliation with card imports, accrual adjustments, unmatched rows and export for review.",
    sourcePath: "Mudita Studios engineering and operations work, 2026",
    sourceLocator:
      "Reviewed work record, spend reconciliation implementation and tests",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "independent-agent-research",
    claim:
      "Builds checkers and workflow experiments for agent tool selection, setup and recovery, including a scripted reservation replay that exposes duplicate writes.",
    sourcePath: "Independent Agent Experience research, 2026",
    sourceLocator:
      "Reviewed work record, product studies and evaluation archives",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },

  {
    id: "resume-summary",
    claim:
      "AI engineer since 2018. Leads engineering across AI products at Mudita Studios, works on Agent Experience in the open, and previously owned the Agent Experience programme at Firecrawl.",
    sourcePath: resume,
    sourceLocator: "Summary, experience dates and public work",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-coding-agent",
    claim:
      "Built a coding agent that turns Slack and Jira requests into draft GitHub pull requests, with sandboxed execution, browser checks, a second model and human review.",
    sourcePath: "Mudita Studios engineering work, 2026",
    sourceLocator: "Coding agent design, isolation and review controls",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-main-engineer",
    claim:
      "Designed a claim verification system that traces findings to business documents and connected data.",
    sourcePath: resume,
    sourceLocator: "Mudita Studios, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-browser-qa",
    claim:
      "Built browser QA that checks behaviour against a ticket and records evidence for human review.",
    sourcePath: resume,
    sourceLocator: "Mudita Studios, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-lead-qualification",
    claim:
      "Built and tested lead qualification and CRM handoff, with outreach blocked on opt-outs and uncertain matches.",
    sourcePath: "Mudita Studios engineering work, 2026",
    sourceLocator: "Reviewed work record, held lead qualification pilot",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-platform-design",
    claim:
      "Built the core of a workflow automation platform from intake to console, SDK and runtime. Mapped requirements to deployments to identify gaps in client onboarding.",
    sourcePath: resume,
    sourceLocator: "Mudita Studios, platform and product maps",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-delivery-platform",
    claim:
      "Owns end-to-end delivery across the studio portfolio, including product definition, architecture and technical direction for engineers and agents.",
    sourcePath: resume,
    sourceLocator: "Mudita Studios, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-requirements-design",
    claim:
      "Used comparative evaluations to simplify a requirements interview workflow, preserving checkpoints, source references, unresolved decisions and acceptance checks.",
    sourcePath: "Mudita Studios product engineering work, 2026",
    sourceLocator:
      "Reviewed work record, requirements architecture and comparison",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "mudita-requirements",
    claim: "Delivered a requirements workflow through Codex and MCP.",
    sourcePath: resume,
    sourceLocator: "Mudita Studios, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-index-skill",
    claim:
      "Paper-index reach rose from 0% without the skill to 100% with it in controlled biomedical agent runs.",
    sourcePath: "https://github.com/firecrawl/skills/pull/10",
    sourceLocator: "Pull request description, measured results",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-hosted-mcp",
    claim:
      "Rebuilt the hosted MCP server with OAuth and a keyless endpoint. Moved credentials out of URLs and added recovery instructions.",
    sourcePath: resume,
    sourceLocator: "Firecrawl, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-hosted-mcp-endpoints",
    claim:
      "Shipped the hosted MCP server's keyless endpoint and its account endpoint with OAuth, then an OAuth-only search endpoint for connector directories.",
    sourcePath: "https://github.com/firecrawl/firecrawl-mcp-server/pull/308",
    sourceLocator: "Pull request #308 and #332 descriptions",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-connectors",
    claim:
      "Firecrawl's Claude and Codex connectors run on the hosted MCP account endpoint with OAuth.",
    sourcePath:
      "https://www.firecrawl.dev/blog/best-mcp-servers-for-developers",
    sourceLocator:
      "FAQ: account OAuth works with interactive clients like Claude and Codex",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-neutral-metadata",
    claim:
      "Rewrote the MCP tool descriptions in neutral terms, reducing tool-metadata tokens by 50%. Paired hosted-agent trials found task success inside the predefined equivalence margin.",
    sourcePath: "https://github.com/firecrawl/firecrawl-mcp-server/pull/340",
    sourceLocator:
      "Pull request description (A/B result); token sizes from the merged commit against its parent",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-harness",
    claim:
      "Built evaluation infrastructure for real coding agents against MCP, CLI, SDKs and skills, daily discovery and usability checks, and a weekly deep research pipeline. Compared candidate and published builds, retained agent traces and distinguished test infrastructure failures from product failures.",
    sourcePath: "Firecrawl Agent Experience work, May to September 2026",
    sourceLocator: "Owner's account; agent-experience history",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-hosted-mcp-rebuild",
    claim:
      "Rebuilt the hosted MCP server from first principles on Firecrawl OAuth and added a separate keyless endpoint.",
    sourcePath: "Firecrawl Agent Experience work, May to September 2026",
    sourceLocator: "Owner's account; hosted MCP pull request train",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-insight-fixes",
    claim:
      "Used daily agent traces to fix API errors and improve documentation. Added CI documentation linting.",
    sourcePath: resume,
    sourceLocator: "Firecrawl, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-launch-dri",
    claim: "Led agent testing for Developer Index and Life Sciences work.",
    sourcePath: resume,
    sourceLocator: "Firecrawl, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-yc",
    claim:
      "Firecrawl is a Y Combinator company from the Summer 2022 batch (S22).",
    sourcePath: "https://www.ycombinator.com/companies/firecrawl",
    sourceLocator: "Company page, batch",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-programme",
    claim:
      "Owned the Agent Experience programme at Firecrawl, covering discovery, usability, deep research and launch work, measuring how agents discover, choose and successfully use the product.",
    sourcePath: resume,
    sourceLocator: "Firecrawl, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "firecrawl-measurement",
    claim:
      "Built a sandboxed evaluation harness with paired tests, cost limits and automated scoring. Traced daily failures back to specific tool calls and source pages.",
    sourcePath: resume,
    sourceLocator: "Firecrawl, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "knit-turnaround",
    claim:
      "Architected the AI pipeline of the Knit research platform and wrote its core: the shared library, data ingestion, the analysis pipeline and agentic deck generation. Survey data becomes checked insights, memos and decks, cutting report turnaround from days to minutes, based on the owner-reported timings.",
    sourcePath: resume,
    sourceLocator: "Knit, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "presentation-engineering",
    claim:
      "Built an OOXML compiler, recovered editable slide objects from PDFs and tested the results in PowerPoint. Also prototypes source-grounded report-to-deck generation.",
    sourcePath: "Independent presentation engineering, 2026",
    sourceLocator: "Reviewed independent presentation-engineering work record",
    sourceType: "work-record",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "epic-search",
    claim:
      "Owned machine learning pipelines for discovery, recommendations and search. Rebuilt Elasticsearch autocomplete, improving results in over 80% of evaluated cases.",
    sourcePath: resume,
    sourceLocator: "Epic! for Kids, role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "osmo-cv",
    claim:
      "Led computer vision work for educational worksheets across India and US teams.",
    sourcePath: resume,
    sourceLocator: "Tangible Play (Osmo), role description",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "whodat-vision",
    claim: "Built a C++ visual feature detector for augmented reality.",
    sourcePath: resume,
    sourceLocator: "Whodat",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "education-sn-bose",
    claim:
      "IIT (BHU) Varanasi, Computer Science and Engineering; SN Bose Scholar and UC Berkeley research intern with Professor Dawn Song.",
    sourcePath: resume,
    sourceLocator: "Education and recognition",
    sourceType: "resume",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "public-agent-experience-guide",
    claim:
      "Publishes the Agent Experience field guide, an agent-readiness rubric, browser checkers for MCP tool descriptions and ARD manifests, a reproducible workflow lab and a public MCP server.",
    sourcePath: "https://agentexperience.tech/",
    sourceLocator:
      "Home page, /tools/mcp-tool-checker/, /tools/ard-json-checker/, /log/ and /connect/",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
  {
    id: "public-consumer-gpu-inference",
    claim:
      "Published scripts, tuning notes and benchmarks for Qwen3.6-35B quantized inference using an 8 GB laptop GPU with CPU offload.",
    sourcePath: "https://github.com/hmishra2250/qwen-3.6-35b-consumer-gpu",
    sourceLocator: "README.md and docs/RESULTS.md",
    sourceType: "public-profile",
    confidentialityLevel: "public",
    approvedForPublicUse: true,
  },
] as const satisfies readonly ProofClaim[];

export type ProofClaimId = (typeof proofClaims)[number]["id"];

export const claimById = (id: ProofClaimId): ProofClaim => {
  const claim = proofClaims.find((entry) => entry.id === id);
  if (!claim) {
    throw new Error(`Unknown proof claim: ${id}`);
  }
  return claim;
};
