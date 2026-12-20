import type { ProofClaimId } from "./proof";

/**
 * Everything the site says, in reading order: the introduction and its
 * map, the work, background, writing, side projects, the closing block, and
 * the resume page.
 *
 * To add a side project, put a new entry at the top of `projects.side`: one
 * line, and a link once the repository is public. Company-specific statements
 * and numbers carry a `proof` id from ./proof.ts. Diagram words live here;
 * their geometry lives in the components.
 */

/** Running text with inline links */
export type Segment = string | { text: string; href: string };

export type ExternalLink = {
  label: string;
  href: string;
};

export type OneLiner = {
  name: string;
  /** Omit while the repository is private; the name then renders as text */
  href?: string;
  line: string;
  /** Short mono note, e.g. a year or a star count */
  meta?: string;
  /** An evidence link for a number in the line */
  evidence?: ExternalLink;
  proof?: ProofClaimId;
};

export type PullRequest = {
  repo: string;
  number: number;
  /** Plain-language summary of what the change did */
  summary: string;
};

/** C4: a date alone, shipped, or a past role */
export type Status = {
  kind: "date" | "shipped" | "previously";
  text: string;
};

/** A node in a diagram: a short name and up to two sublabel lines */
export type DiagramNode = { name: string; sub?: string[] };

/** What every figure carries besides its drawing: a caption per step and at rest */
type Playable = {
  label: string;
  /** One sentence for screen readers */
  desc: string;
  /** One caption per step, in order */
  steps: string[];
  /** The caption at rest, with every step shown */
  rest: string;
};

/** The flow form: the coding agent */
export type CodingAgentDiagram = Playable & {
  zone: string;
  nodes: [
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
  ];
  edges: Record<"revise" | "patch" | "pass" | "reply", string>;
};

/** The loop form: six stations clockwise, an entry, a return and a side input */
export type LoopDiagram = Playable & {
  entry: string;
  retest: string;
  stations: [
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
    DiagramNode,
  ];
  side: DiagramNode;
};

/** The before-and-after form: one server, then two endpoints */
export type BeforeAfterDiagram = Playable & {
  /** A name per step, for the step buttons */
  stepNames: [string, string, string];
  toggle: { label: string; before: string; after: string };
  before: {
    label: string;
    edge: string;
    agent: DiagramNode;
    server: DiagramNode;
  };
  after: {
    label: string;
    agent: DiagramNode;
    account: DiagramNode;
    keyless: DiagramNode;
  };
};

/** C14: one metric, before and after, relative where the source is relative */
export type BeforeAfterMetric = {
  display?: "outcome";
  name: string;
  before: { value: number; text: string };
  after: { value: number; text: string };
};

/** C14: a measurement with its pull request and one bar per condition */
export type MeasureGroup = {
  title: string;
  pr: PullRequest;
  rows: { label: string; value: number; text: string }[];
  proof: ProofClaimId[];
};

const github = "https://github.com/hmishra2250";

export const links = {
  github,
  linkedin: "https://www.linkedin.com/in/hmishra2250/",
  x: "https://x.com/hmishra2250",
  agentExperience: "https://agentexperience.tech/",
  agentExperienceGuides: "https://agentexperience.tech/insights/",
  resume: "/resume",
  muditaStudy: "/work/mudita",
  firecrawlPullRequests:
    "https://github.com/search?q=org%3Afirecrawl+author%3Ahmishra2250+is%3Amerged+is%3Apublic&type=pullrequests",
} as const;

export const pullRequestUrl = (pr: PullRequest) =>
  `https://github.com/firecrawl/${pr.repo}/pull/${pr.number}`;

export const hero = {
  name: "Himadri Mishra",
  role: "AI engineer",
  location: "Remote, India",
  punchline: "I build agents. Then I try to break them.",
  lead: [
    "I lead AI product engineering at ",
    { text: "Mudita Studios", href: links.muditaStudy },
    ". Previously, I led Agent Experience at ",
    { text: "Firecrawl", href: "/#harness" },
    ".",
  ] satisfies Segment[],
  action: "Explore work",
  selected: "Selected work",
  previews: [
    {
      company: "Mudita Studios",
      label: "01 · The agent",
      title: "From ticket to pull request",
      summary:
        "I built a coding agent that shows reviewers how it tested each requirement in a browser.",
    },
    {
      company: "Firecrawl",
      label: "02 · The tools",
      title: "A lighter MCP server",
      summary:
        "I cut tool metadata tokens by 50%. Paired tests showed equivalent task success.",
    },
    {
      company: "Firecrawl",
      label: "03 · The tests",
      title: "How agents choose tools",
      summary:
        "I built daily benchmarks to see which tools agents picked and why tasks failed.",
    },
  ],
  guide: "Read my field guide",
  proof: [
    "resume-summary",
    "firecrawl-yc",
    "firecrawl-hosted-mcp",
    "mudita-delivery-platform",
    "mudita-coding-agent",
    "firecrawl-programme",
  ] satisfies ProofClaimId[],
};

/** Public case study, reconciled from the approved Mudita experience entry. */
export const muditaStudy = {
  title: "From customer workflows to working products.",
  lead: "I own end-to-end delivery across the studio portfolio: client automation, business diagnostics and internal developer tools. I define scope and architecture, guide engineers and decide where agents can act independently and where people review the work.",
  contact: "Talk with me on LinkedIn",
  back: "Back to selected work",
  read: "Read the Mudita case study",
  facts: [
    { label: "My role", value: "AI Product Engineer" },
    { label: "Ownership", value: "Product scope, architecture and delivery" },
    { label: "Working with", value: "Engineers, analysts and agents" },
  ],
  portfolio: {
    label: "Portfolio decisions",
    title: "Start with the customer workflow.",
    intro:
      "I mapped customer workflows to requirements, code and live environments across products. This made the gaps between deployed software and a complete customer journey visible, along with the team responsible for the next step.",
    decisions: [
      {
        label: "Client automation",
        title: "Connect intake to execution.",
        decision:
          "I built the core path from client intake and the operator console to the SDK and runtime.",
        result:
          "The runtime supports multiple sandbox providers. In staging, it called a model without exposing the API key to sandboxed code.",
        proof: ["mudita-platform-design", "mudita-runtime-boundary"],
      },
      {
        label: "Requirements",
        title: "Keep decisions separate from questions.",
        decision:
          "I compared interview formats and redesigned how conversations and source documents become specifications.",
        result:
          "Teams can distinguish decisions from open questions. I delivered the workflow in production through Codex and MCP.",
        proof: ["mudita-requirements-design", "mudita-requirements"],
      },
      {
        label: "Business diagnostics",
        title: "Keep findings connected to their sources.",
        decision:
          "I built claim verification into the analysis workflow so analysts can trace findings to documents and connected data.",
        result:
          "Analysts can share signed reports with company details hidden while retaining the source trail behind the findings.",
        proof: ["mudita-main-engineer", "mudita-report-sharing"],
      },
    ],
    proof: ["mudita-delivery-platform", "mudita-platform-design"],
  },
  review: {
    label: "Development and QA",
    title: "Give reviewers evidence for each requirement.",
    story:
      "I designed how developers and QA agents work together. The coding agent turns Slack and Jira requests into draft pull requests. A browser agent checks the acceptance criteria and saves evidence as the run progresses.",
    points: [
      "A second model reviews the diff, and independent checks run before human review. An interrupted browser run still leaves evidence that an engineer can inspect.",
      "Engineers decide what to merge. I also revised the rules for handing development and QA work between agents and people.",
    ],
    proof: [
      "mudita-coding-agent",
      "mudita-browser-qa",
      "mudita-workflow-leadership",
    ],
  },
  closing: {
    label: "Work with me",
    title: "Have a product workflow in mind?",
    line: "Talk with me about AI products, developer tools and how engineers review agent work.",
  },
  proof: ["mudita-delivery-platform"],
} satisfies {
  title: string;
  lead: string;
  contact: string;
  back: string;
  read: string;
  facts: { label: string; value: string }[];
  portfolio: {
    label: string;
    title: string;
    intro: string;
    decisions: {
      label: string;
      title: string;
      decision: string;
      result: string;
      proof: ProofClaimId[];
    }[];
    proof: ProofClaimId[];
  };
  review: {
    label: string;
    title: string;
    story: string;
    points: string[];
    proof: ProofClaimId[];
  };
  closing: { label: string; title: string; line: string };
  proof: ProofClaimId[];
};

/** The words on every figure player */
export const player = {
  play: "Play",
  pause: "Pause",
  previous: "Previous step",
  next: "Next step",
  step: "Step",
  of: "of",
  playing: "Playing",
  paused: "Paused",
};

/** A substantial piece of work: a figure, what it does, and its evidence. */
export type WorkRecord = {
  /** Anchor on the home page */
  id: string;
  status: Status;
  title: string;
  story: string;
  points: string[];
  prs: PullRequest[];
  proof: ProofClaimId[];
};

export const work = {
  label: "Work",
  title: "Behind the work.",
  allLink: "All merged pull requests",
  featured: {
    id: "coding-agent",
    status: {
      kind: "date",
      text: "Mudita Studios · since May 2026",
    } satisfies Status,
    title: "How I lead product engineering at Mudita Studios",
    story:
      "I lead delivery across our products, from the first requirements to production. I work with engineers to decide what customers need to do, design the systems behind those workflows and build the parts we can reuse.",
    points: [
      "On a workflow automation platform, I built the core of the operator console, SDK and runtime. I mapped each step of client onboarding to the code running in each environment. That exposed gaps a list of deployed services could hide.",
      "I also build tools for our own team. I redesigned a requirements interview so engineers can see which decisions a customer made and which questions are still open.",
      "The diagram shows the coding agent I built. It turns a Slack or Jira ticket into a draft pull request. A browser agent saves evidence for each requirement as it goes, so a reviewer can inspect the work even if the run stops.",
    ],
    evidence: [{ label: "Resume, Mudita Studios", href: "/resume" }],
    diagram: {
      label: "Fig. 1 · From ticket to human review",
      desc: "A coding agent works on a Slack or Jira ticket in a sandbox without keys, a second model reviews the diff, and the patch must pass independent checks before a person reviews the draft or requests changes.",
      zone: "Sandbox · no keys",
      nodes: [
        { name: "Request", sub: ["Slack or Jira"] },
        { name: "Coding agent", sub: ["writes code and tests"] },
        { name: "Second model", sub: ["reviews the diff"] },
        { name: "Independent checks", sub: ["tests and browser QA"] },
        { name: "Draft pull request", sub: ["agent cannot merge"] },
        { name: "Human review", sub: ["merges or replies"] },
      ],
      edges: {
        revise: "Revise",
        patch: "Patch only",
        pass: "Pass",
        reply: "Reply · same PR",
      },
      steps: [
        "A request arrives in Slack or Jira.",
        "The agent works in a fresh sandbox with no credentials, writing the change and its tests.",
        "A second model that did not write the code reviews the diff and can send it back.",
        "Only a patch leaves. The tests run again outside the sandbox, and pages load in a real browser.",
        "The checks pass and a draft pull request opens. The agent cannot merge.",
        "A person reviews. A reply in the same thread updates the same pull request.",
      ],
      rest: "Only the patch leaves the sandbox. A person decides whether to merge it.",
    } satisfies CodingAgentDiagram,
    proof: [
      "mudita-coding-agent",
      "mudita-browser-qa",
      "mudita-delivery-platform",
      "mudita-requirements-design",
      "mudita-platform-design",
      "mudita-workflow-leadership",
    ] satisfies ProofClaimId[],
  },
  mcp: {
    id: "hosted-mcp",
    status: {
      kind: "shipped",
      text: "Shipped · Firecrawl · July 2026",
    } satisfies Status,
    title: "Firecrawl's hosted MCP server, rebuilt",
    story:
      "I moved API keys out of connection URLs. Agents can now connect with OAuth for account access or use a separate keyless endpoint.",
    points: [
      "A revoked credential used to hide the instructions for fixing it. I made the next step visible while keeping tool execution blocked.",
    ],
    diagram: {
      label: "Fig. 2 · How agents connect to MCP",
      desc: "The original connection URL contained an API key. The new server offers a choice between account access through OAuth and a keyless endpoint.",
      stepNames: ["Before", "Account endpoint", "Keyless endpoint"],
      toggle: {
        label: "Show the server before or after the rebuild",
        before: "Before",
        after: "After",
      },
      before: {
        label: "Before",
        edge: "Key in URL",
        agent: { name: "Agent", sub: ["any client"] },
        server: {
          name: "Single endpoint",
          sub: ["sign-in could fail"],
        },
      },
      after: {
        label: "After",
        agent: { name: "Agent", sub: ["any client"] },
        account: { name: "Account endpoint", sub: ["Firecrawl OAuth"] },
        keyless: { name: "Keyless endpoint", sub: ["no account needed"] },
      },
      steps: [
        "The old connection URL carried an API key and the sign-in flow could fail.",
        "The account endpoint uses Firecrawl OAuth.",
        "The keyless endpoint lets an agent start without signing up.",
      ],
      rest: "Agents can sign in with OAuth or start without an account.",
    } satisfies BeforeAfterDiagram,
    chart: {
      label: "Paired A/B test · hosted agent tasks",
      keys: { before: "Before", after: "After" },
      metrics: [
        {
          name: "Tool-metadata tokens",
          before: { value: 1, text: "baseline" },
          after: { value: 0.5, text: "50% fewer" },
        },
        {
          name: "Task success · within predefined equivalence margin",
          display: "outcome",
          before: { value: 1, text: "baseline" },
          after: { value: 1, text: "equivalent" },
        },
      ] satisfies BeforeAfterMetric[],
      proof: ["firecrawl-neutral-metadata"] satisfies ProofClaimId[],
    },
    prs: [
      {
        repo: "firecrawl-mcp-server",
        number: 308,
        summary: "Keyless and account endpoints",
      },
      {
        repo: "firecrawl-mcp-server",
        number: 332,
        summary: "OAuth-only search endpoint",
      },
      {
        repo: "firecrawl-mcp-server",
        number: 363,
        summary: "Complete eligible tasks without changing credentials",
      },
      {
        repo: "firecrawl-mcp-server",
        number: 365,
        summary: "Recovery after access is revoked",
      },
      {
        repo: "firecrawl-docs",
        number: 1158,
        summary: "Hosted connection modes",
      },
      {
        repo: "firecrawl-mcp-server",
        number: 340,
        summary: "A/B test of neutral tool descriptions",
      },
    ],
    proof: [
      "firecrawl-hosted-mcp",
      "firecrawl-hosted-mcp-endpoints",
      "firecrawl-hosted-mcp-rebuild",
      "firecrawl-neutral-metadata",
    ] satisfies ProofClaimId[],
  },
  harness: {
    id: "harness",
    status: {
      kind: "previously",
      text: "Previously · Firecrawl · 2026",
    } satisfies Status,
    title: "The Agent Experience programme",
    story:
      "I owned Agent Experience at Firecrawl, researching whether agents discovered the product, chose it and completed the task. Daily evaluations and weekly deep research traced failures back to tool calls and source pages so we could choose what to fix.",
    points: [
      "I compared candidate and published builds in Claude Code, Codex, Cursor and OpenCode, separating infrastructure errors from product failures. Research informed fixes to API errors, SDK examples and skill delivery for Life Sciences and Developer Index.",
      "I fixed a plugin manifest that left out a research skill. The controlled comparison below supplied the skill directly and measured whether agents reached the paper index.",
      "In a separate test on unrelated tasks, agents called the paper index 0% of the time.",
    ],
    diagram: {
      label: "Fig. 3 · Testing a fix with agents",
      desc: "A harness compares agents on two builds, checks their traces and combines the findings with separate search checks to guide fixes for the next run.",
      entry: "New releases",
      retest: "Re-test",
      stations: [
        { name: "Pair builds" },
        { name: "Run agents" },
        { name: "Save every trace" },
        { name: "Check, then judge" },
        { name: "Report findings" },
        { name: "Fix the product" },
      ],
      side: { name: "Search checks without agents" },
      steps: [
        "Pin the candidate build and the published one: a new release, or a fix to re-test.",
        "Run Claude Code, Codex, Cursor and OpenCode in sandboxes set up like a user's.",
        "Keep every tool call, page read and answer, raw.",
        "Check the facts first, then judge the run.",
        "Report findings, with every quote checked against its run. Search checks without agents feed in here.",
        "Use the findings to change docs, APIs, MCP or packaging. Compare candidate builds with published releases.",
      ],
      rest: "The harness runs real coding agents against candidate and published builds in paired tests.",
    } satisfies LoopDiagram,
    measures: {
      label: "Research skill delivery and controlled reach",
      groups: [
        {
          title: "Paper-index reach · controlled biomedical agent runs",
          pr: { repo: "skills", number: 10, summary: "Research-index skill" },
          rows: [
            {
              label: "With the research-index skill",
              value: 1,
              text: "100%",
            },
            { label: "Without the skill", value: 0, text: "0%" },
          ],
          proof: ["firecrawl-index-skill", "firecrawl-launch-dri"],
        },
      ] satisfies MeasureGroup[],
    },
    proof: [
      "firecrawl-programme",
      "firecrawl-measurement",
      "firecrawl-harness",
      "firecrawl-insight-fixes",
      "firecrawl-index-scope",
    ] satisfies ProofClaimId[],
  },
};

/** One role on the to-scale timeline. Months are YYYY-MM; no end means ongoing. */
export type Role = {
  name: string;
  /** A shorter name for the bar, when the full one does not fit */
  short?: string;
  from: string;
  to?: string;
  /** Concurrent roles take the second lane */
  lane: 0 | 1;
  proof: ProofClaimId;
};

/** A capability tile; `roles` are indices into `background.roles` it lights */
export type Area = {
  label: string;
  text: string;
  meta: string;
  roles: number[];
  proof: ProofClaimId[];
};

export const background = {
  label: "Before agents",
  title: "Production ML since 2018.",
  axis: { from: 2013, to: 2027, ticks: [2013, 2018, 2023, 2026] },
  timelineDesc:
    "Timeline, to scale: IIT (BHU) Varanasi 2013 to 2018, Whodat 2018 to 2019, Osmo 2019 to 2023, Epic! for Kids 2023 to 2024, Knit 2025 to 2026, then Firecrawl and Mudita Studios side by side from May 2026.",
  roles: [
    {
      name: "IIT (BHU) Varanasi",
      short: "IIT (BHU)",
      from: "2013-07",
      to: "2018-05",
      lane: 0,
      proof: "education-sn-bose",
    },
    {
      name: "Whodat",
      from: "2018-07",
      to: "2019-08",
      lane: 0,
      proof: "whodat-vision",
    },
    {
      name: "Osmo",
      from: "2019-09",
      to: "2023-02",
      lane: 0,
      proof: "osmo-cv",
    },
    {
      name: "Epic! for Kids",
      short: "Epic!",
      from: "2023-02",
      to: "2024-05",
      lane: 0,
      proof: "epic-search",
    },
    {
      name: "Knit",
      from: "2025-05",
      to: "2026-04",
      lane: 0,
      proof: "knit-turnaround",
    },
    {
      name: "Firecrawl",
      from: "2026-05",
      to: "2026-09",
      lane: 1,
      proof: "firecrawl-programme",
    },
    {
      name: "Mudita Studios",
      from: "2026-05",
      lane: 0,
      proof: "mudita-coding-agent",
    },
  ] satisfies Role[],
  areas: [
    {
      label: "LLM pipelines",
      text: "At Knit, I designed the pipeline from survey data through sandboxed Python analysis and finding checks to memos and decks. It cut report turnaround from days to minutes. The shared runtime handled model fallbacks, retries and partial reruns.",
      meta: "2025 to 2026 · Knit",
      roles: [4],
      proof: ["knit-turnaround"],
    },
    {
      label: "Search and recommendations",
      text: "I owned search and recommendations for a children’s reading app. Rebuilding Elasticsearch autocomplete improved results in over 80% of evaluated cases.",
      meta: "2023 to 2024 · Epic! for Kids",
      roles: [3],
      proof: ["epic-search"],
    },
    {
      label: "Computer vision",
      text: "At Osmo, I led computer vision work across India and US teams to detect shaded worksheet regions in real time. Earlier, I wrote a C++ feature detector for augmented reality.",
      meta: "2018 to 2023 · Osmo, Whodat",
      roles: [1, 2],
      proof: ["osmo-cv", "whodat-vision"],
    },
    {
      label: "Research",
      text: "Computer Science. SN Bose Scholar, with a research internship at UC Berkeley under Professor Dawn Song.",
      meta: "2013 to 2018 · IIT (BHU) Varanasi",
      roles: [0],
      proof: ["education-sn-bose"],
    },
  ] satisfies Area[],
};

export type LatestItem = {
  date: string;
  title: string;
  href: string;
  /** Mono label: Guide, Release, Experiment */
  kind: string;
};

/** What I write, selected by hand; newest first. */
export const latest = {
  label: "Writing",
  title: "Agent Experience.",
  proof: "public-agent-experience-guide" satisfies ProofClaimId,
  items: [
    {
      date: "15 Dec 2026",
      title: "Write tool descriptions an agent can act on",
      href: "https://agentexperience.tech/insights/tool-descriptions/",
      kind: "Guide",
    },
    {
      date: "Build log",
      title: "Why retrying a successful write created a duplicate reservation",
      href: "https://agentexperience.tech/log/",
      kind: "Experiment",
    },
    {
      date: "Browser tool",
      title: "Check MCP tool descriptions against their schemas",
      href: "https://agentexperience.tech/tools/mcp-tool-checker/",
      kind: "Tool",
    },
  ] satisfies LatestItem[],
};

/** Side projects, the distinctive ones first; everything else is on GitHub. */
export const projects = {
  label: "On the side",
  title: "Built on the side.",
  allLink: "Everything on GitHub",
  side: [
    {
      name: "Agent workflow research",
      line: "I build checkers and workflow experiments to study tool selection, setup and recovery. A reservation replay shows why a successful answer can still leave duplicate records.",
      meta: "2026",
      proof: "independent-agent-research",
    },
    {
      name: "Talkies",
      href: `${github}/talkies`,
      line: "Dictate locally on macOS and Linux. Ask a question about a meeting and jump to the passage that supports the answer.",
      meta: "2026",
    },
    {
      name: "Editable PowerPoint generation",
      line: "I built an OOXML compiler that recovers PDF text and charts as editable slides. I check files in PowerPoint because schema validation missed a chart that triggered repair. Source-grounded deck authoring is a separate prototype.",
      meta: "2026",
      proof: "presentation-engineering",
    },
    {
      name: "Handwrite Font Maker",
      href: `${github}/handwrite-font-maker`,
      line: "Photograph a sheet of handwriting, review each letter and export the accepted shapes as a font. Private alpha with public source.",
      meta: "2026",
    },
    {
      name: "Qwen3.6-35B on an 8 GB laptop GPU",
      href: `${github}/qwen-3.6-35b-consumer-gpu`,
      line: "Scripts, tuning notes and benchmarks for quantized inference with GPU and CPU offload.",
      meta: "2026",
      evidence: {
        label: "RESULTS.md",
        href: `${github}/qwen-3.6-35b-consumer-gpu/blob/main/docs/RESULTS.md`,
      },
      proof: "public-consumer-gpu-inference",
    },
    {
      name: "cctv-edge",
      href: `${github}/cctv-edge`,
      line: "A local web console for an NVR, with nothing exposed to the internet.",
      meta: "2026",
    },
  ] satisfies OneLiner[],
};

export type SocialId = "github" | "linkedin" | "x";

export const socials = [
  { id: "github", label: "GitHub", href: links.github },
  { id: "linkedin", label: "LinkedIn", href: links.linkedin },
  { id: "x", label: "X", href: links.x },
] as const satisfies readonly { id: SocialId; label: string; href: string }[];

/** C10: the end of the page, on ink */
export const closing = {
  label: "The full record",
  title: "Resume, and where I write.",
  action: "Read the resume",
  links: [
    { label: "Agent Experience", href: links.agentExperience },
    ...socials.map(({ label, href }) => ({ label, href })),
  ] satisfies ExternalLink[],
};

/** The resume page around the one-page PDF */
export const resumePage = {
  label: "Resume",
  title: "The one-page resume.",
  download: "Download resume",
  preview: "Open the full-size resume",
  cv: "Two-page CV",
  glanceLabel: "At a glance",
  roles: [
    {
      title: "AI Product Engineer · Mudita Studios",
      dates: "May 2026 to now",
      current: true,
      proof: "mudita-coding-agent",
    },
    {
      title: "Agent Experience Engineer · Firecrawl",
      dates: "May to September 2026",
      current: false,
      proof: "firecrawl-programme",
    },
    {
      title: "Senior AI Engineer · Knit",
      dates: "May 2025 to April 2026",
      current: false,
      proof: "knit-turnaround",
    },
    {
      title: "Senior Research Engineer · Epic! for Kids",
      dates: "February 2023 to May 2024",
      current: false,
      proof: "epic-search",
    },
    {
      title: "Senior Research Engineer · Osmo",
      dates: "September 2019 to February 2023",
      current: false,
      proof: "osmo-cv",
    },
    {
      title: "Deep Learning Engineer · Whodat",
      dates: "July 2018 to August 2019",
      current: false,
      proof: "whodat-vision",
    },
    {
      title: "IIT (BHU) Varanasi · Computer Science",
      dates: "2013 to 2018",
      current: false,
      proof: "education-sn-bose",
    },
  ] satisfies {
    title: string;
    dates: string;
    current: boolean;
    proof: ProofClaimId;
  }[],
  homeCard: {
    label: "The three systems",
    title: "See each one running, on the home page",
    line: "The coding agent, the hosted MCP server and the harness.",
    href: "/#work",
  },
};

/** Home sections in order; the first three are the header's anchors. */
export const sections = [
  { id: "work", label: "Work" },
  { id: "background", label: "Background" },
  { id: "latest", label: "Writing" },
  { id: "projects", label: "On the side" },
] as const;

/** Every in-page anchor besides the sections, for link validation */
export const anchors = [work.featured.id, work.mcp.id, work.harness.id];

/** Every pull request the page cites, for validation */
export const pullRequests = (): PullRequest[] => [
  ...work.mcp.prs,
  ...work.harness.measures.groups.map((group) => group.pr),
];
