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
  firecrawlPullRequests:
    "https://github.com/pulls?q=is%3Apr+author%3Ahmishra2250+org%3Afirecrawl+is%3Amerged",
} as const;

export const pullRequestUrl = (pr: PullRequest) =>
  `https://github.com/firecrawl/${pr.repo}/pull/${pr.number}`;

/** A node of the path map: a short name and one subline */
export type MapNode = { name: string; sub: string };

/** C12: one system's mark under the map, and the record it opens */
export type MapMark = {
  /** The pin's number on the map */
  pin: string;
  label: string;
  title: string;
  meta: string;
  href: string;
};

/** C17: FIG. 0, a generic agent path with each system pinned where it sits */
export type PathMapWords = {
  label: string;
  /** One sentence for screen readers */
  desc: string;
  nodes: { person: MapNode; agent: MapNode; tools: MapNode; product: MapNode };
  edges: { request: string; call: string; api: string };
  tests: string;
  marks: [MapMark, MapMark, MapMark];
  marksLabel: string;
  play: string;
  pause: string;
  playing: string;
  paused: string;
};

export const hero = {
  name: "Himadri Mishra",
  role: "AI engineer",
  location: "Remote, India",
  punchline:
    "I build agents, the tools they call, and the tests that check both.",
  /** One line of context: since when, now, in the open, before */
  lead: [
    "AI engineer since 2018. I build AI products at ",
    { text: "Mudita Studios", href: "/#coding-agent" },
    " and write ",
    { text: "Agent Experience", href: links.agentExperience },
    "; before that, Firecrawl (YC S22).",
  ] satisfies Segment[],
  action: "See each part",
  map: {
    label: "Fig. 0 · Where each system sits on an agent's path",
    desc: "A person asks an agent for a change; the agent calls tools, such as an MCP server, a CLI or an SDK, and the tools call the product's API. Mark 01, the coding agent, sits at the agent; mark 02, the hosted MCP server, sits at the tools; mark 03, the harness, runs real agents down the whole path for each release.",
    nodes: {
      person: { name: "Person", sub: "asks for a change" },
      agent: { name: "Agent", sub: "plans, calls tools" },
      tools: { name: "Tools", sub: "MCP server · CLI · SDK" },
      product: { name: "Product", sub: "API, docs, site" },
    },
    edges: { request: "Request", call: "Tool call", api: "API call" },
    tests: "A harness runs real agents down this path for each release",
    marks: [
      {
        pin: "01",
        label: "01 · The agent",
        title: "A coding agent for Slack and Jira",
        meta: "Mudita Studios · now",
        href: "/#coding-agent",
      },
      {
        pin: "02",
        label: "02 · The tools",
        title: "The hosted MCP server, rebuilt",
        meta: "Firecrawl · shipped July 2026",
        href: "/#hosted-mcp",
      },
      {
        pin: "03",
        label: "03 · The tests",
        title: "The Agent Experience harness",
        meta: "Firecrawl · previously",
        href: "/#harness",
      },
    ],
    marksLabel: "The three systems",
    play: "Play",
    pause: "Pause",
    playing: "Playing",
    paused: "Paused",
  } satisfies PathMapWords,
  proof: [
    "resume-summary",
    "firecrawl-yc",
    "firecrawl-hosted-mcp",
    "mudita-coding-agent",
    "firecrawl-programme",
  ] satisfies ProofClaimId[],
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
  title: "Each part, up close.",
  allLink: "All merged pull requests",
  featured: {
    id: "coding-agent",
    status: {
      kind: "date",
      text: "Mudita Studios · since May 2026",
    } satisfies Status,
    title: "A coding agent that answers Slack and Jira with pull requests",
    story:
      "Someone asks for a change. The agent writes it in a sandbox with no credentials, a second model reviews the diff, and only a patch leaves.",
    points: [
      "Tests and browser checks run again outside the sandbox. A person reviews the draft; the bot cannot merge.",
    ],
    evidence: [{ label: "Resume, Mudita Studios", href: "/resume" }],
    diagram: {
      label: "Fig. 1 · Inside the agent",
      desc: "A request in Slack starts a coding agent in a sandbox with no credentials; a second model reviews its diff and can send it back; only the patch leaves; checks outside the agent's reach run before a draft pull request goes to a person, whose reply sends the work back.",
      zone: "Sandbox · no keys",
      nodes: [
        { name: "Request", sub: ["Slack · Jira ticket"] },
        { name: "Coding agent", sub: ["explores, codes, tests"] },
        { name: "Second model", sub: ["reviews the diff"] },
        { name: "Independent checks", sub: ["tests · browser · proof"] },
        { name: "Draft pull request", sub: ["bot cannot merge"] },
        { name: "Person reviews", sub: ["merges or replies"] },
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
        "The checks pass and a draft pull request opens. The bot cannot merge.",
        "A person reviews. A reply in the same thread updates the same pull request.",
      ],
      rest: "A ticket in, a draft pull request out, checked outside the sandbox.",
    } satisfies CodingAgentDiagram,
    proof: ["mudita-coding-agent"] satisfies ProofClaimId[],
  },
  mcp: {
    id: "hosted-mcp",
    status: {
      kind: "shipped",
      text: "Shipped · Firecrawl · July 2026",
    } satisfies Status,
    title: "Firecrawl's hosted MCP server, rebuilt",
    story:
      "The old server took the API key in the URL, and its sign-in was wired wrong. I rebuilt it on Firecrawl's OAuth, with one endpoint for accounts and one that needs none.",
    points: [] as string[],
    diagram: {
      label: "Fig. 2 · Inside the tools",
      desc: "Before, an agent reached one server with an API key in the URL and an OAuth flow that was mis-wired and often failed. After, an agent signs in with Firecrawl OAuth to an account endpoint, or uses a keyless endpoint that needs no account.",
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
          name: "One server",
          sub: ["key in the URL", "OAuth mis-wired"],
        },
      },
      after: {
        label: "After",
        agent: { name: "Agent", sub: ["any client"] },
        account: { name: "Account endpoint", sub: ["Firecrawl OAuth"] },
        keyless: { name: "Keyless endpoint", sub: ["no account needed"] },
      },
      steps: [
        "Before: the API key sat in the URL, and the OAuth flow was wired wrong, so sign-in failed a lot.",
        "After: one endpoint for accounts, signed in with Firecrawl OAuth.",
        "And one that needs no account, so an agent can start without signing up.",
      ],
      rest: "One server with the key in the URL, rebuilt as two endpoints: one for accounts, one that needs none.",
    } satisfies BeforeAfterDiagram,
    chart: {
      label: "Paired A/B test · relative to the published build",
      keys: { before: "Before", after: "After" },
      metrics: [
        {
          name: "Tool-metadata tokens",
          before: { value: 1, text: "baseline" },
          after: { value: 0.5, text: "half" },
        },
        {
          name: "Task success",
          before: { value: 1, text: "baseline" },
          after: { value: 1, text: "same" },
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
        summary: "Keyless recovery",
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
    title: "The Agent Experience harness",
    story:
      "Before a release shipped, Claude Code, Codex, Cursor and OpenCode ran the new build against the published one. Every finding went back into the product, and the next run tested the fix.",
    points: [] as string[],
    diagram: {
      label: "Fig. 3 · Inside the tests",
      desc: "A loop of six steps, pin the builds, run real agents, keep every trace, check then judge, report findings and fix the product, then back to the first step to re-test; new releases enter at the first step, and search checks without agents feed the findings.",
      entry: "New releases",
      retest: "Re-test",
      stations: [
        { name: "Pin the builds" },
        { name: "Run real agents" },
        { name: "Keep every trace" },
        { name: "Check, then judge" },
        { name: "Report findings" },
        { name: "Fix the product" },
      ],
      side: { name: "Search checks, no agents" },
      steps: [
        "Pin the candidate build and the published one: a new release, or a fix to re-test.",
        "Run Claude Code, Codex, Cursor and OpenCode in sandboxes set up like a user's.",
        "Keep every tool call, page read and answer, raw.",
        "Check the facts first, then judge the run.",
        "Report findings, with every quote checked against its run. Search checks without agents feed in here.",
        "Fix the docs, API, MCP server or website. The next run tests the fix.",
      ],
      rest: "Before a release shipped, real coding agents ran the candidate build against the published one, in a paired A/B test.",
    } satisfies LoopDiagram,
    measures: {
      label: "Measured in two pull requests",
      groups: [
        {
          title: "Agents that reached the new paper index",
          pr: { repo: "skills", number: 10, summary: "Research-index skill" },
          rows: [
            {
              label: "With the research-index skill, 48 runs",
              value: 1,
              text: "100%",
            },
            { label: "Without it, 48 runs", value: 0, text: "0%" },
          ],
          proof: ["firecrawl-index-skill", "firecrawl-launch-dri"],
        },
        {
          title: "Runs that used Firecrawl search, not the built-in one",
          pr: {
            repo: "firecrawl-mcp-server",
            number: 240,
            summary: "Search routing instructions",
          },
          rows: [
            { label: "Claude Code, 15 runs", value: 1, text: "100%" },
            { label: "Codex, 15 runs", value: 0.67, text: "67%" },
          ],
          proof: ["firecrawl-routing-instructions"],
        },
      ] satisfies MeasureGroup[],
    },
    proof: [
      "firecrawl-programme",
      "firecrawl-measurement",
      "firecrawl-harness",
      "firecrawl-insight-fixes",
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
      proof: "mudita-main-engineer",
    },
  ] satisfies Role[],
  areas: [
    {
      label: "LLM pipelines",
      text: "I designed the AI pipeline of Knit's research platform; reports that took 2-3 days now take under an hour.",
      meta: "2025 to 2026 · Knit",
      roles: [4],
      proof: ["knit-turnaround"],
    },
    {
      label: "Search and recommendations",
      text: "Search and recommendations for a children's reading app, and their ML platform.",
      meta: "2023 to 2024 · Epic! for Kids",
      roles: [3],
      proof: ["epic-search"],
    },
    {
      label: "Computer vision",
      text: "Worksheet recognition for a kids' learning product, and feature detection for augmented reality.",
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
      date: "12 Oct 2026",
      title: "What does an AX engineer do?",
      href: "https://agentexperience.tech/insights/what-does-an-ax-engineer-do/",
      kind: "Guide",
    },
    {
      date: "09 Oct 2026",
      title: "Agent readiness scores compared",
      href: "https://agentexperience.tech/insights/agent-readiness-scores-compared/",
      kind: "Guide",
    },
    {
      date: "30 Sep 2026",
      title: "How to expose a 3,000-operation API to agents",
      href: "https://agentexperience.tech/insights/large-api-surfaces-for-agents/",
      kind: "Guide",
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
      name: "Talkies",
      href: `${github}/talkies`,
      line: "Dictation for Linux: hold a key, speak, and the text is pasted at your cursor.",
      meta: "2026",
    },
    {
      name: "Qwen3.6-35B on an 8 GB laptop GPU",
      href: `${github}/qwen-3.6-35b-consumer-gpu`,
      line: "43 tokens per second with 128K context, with scripts and a benchmark.",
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
  download: "Download the resume",
  cv: "Two-page CV",
  glanceLabel: "At a glance",
  roles: [
    {
      title: "AI Product Engineer · Mudita Studios",
      dates: "May 2026 to now",
      current: true,
      proof: "mudita-main-engineer",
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
