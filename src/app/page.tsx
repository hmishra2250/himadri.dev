import type { Metadata } from "next";
import type { ReactNode } from "react";
import Image from "next/image";
import {
  ArrowLink,
  Background,
  BeforeAfterChart,
  Chips,
  EvidenceRow,
  FigurePlayer,
  LinkRow,
  MeasuresChart,
  Section,
  Status,
} from "@/components/ds";
import { RouteJsonLd } from "@/components/seo/RouteJsonLd";
import {
  background,
  closing,
  hero,
  latest,
  links,
  muditaStudy,
  projects,
  pullRequestUrl,
  sections,
  work,
  type OneLiner,
  type PullRequest,
  type Segment,
  type Status as StatusData,
} from "@/content/site";
import { buildPageMetadata } from "@/lib/seo";

export const dynamic = "error";

export const metadata: Metadata = buildPageMetadata("/");

const prChips = (prs: readonly PullRequest[]) =>
  prs.map((pr) => ({
    label: `${pr.repo} #${pr.number}`,
    href: pullRequestUrl(pr),
  }));

/** Running text with inline links */
function Text({ segments }: { segments: readonly Segment[] }) {
  return (
    <>
      {segments.map((segment, index) =>
        typeof segment === "string" ? (
          segment
        ) : (
          <a key={index} className="hm-link" href={segment.href}>
            {segment.text}
            {segment.href.startsWith("https://") ? (
              <span aria-hidden="true">{"\u00a0↗"}</span>
            ) : null}
          </a>
        ),
      )}
    </>
  );
}

/** C8 rows for side projects: a link row, or chips when the line has a number */
function ProjectRows({ items }: { items: readonly OneLiner[] }) {
  return (
    <div className="hm-rows">
      {items.map((item) =>
        item.evidence || !item.href ? (
          <EvidenceRow
            key={item.name}
            meta={item.meta}
            title={
              item.href ? (
                <a className="hm-link" href={item.href}>
                  {item.name}
                </a>
              ) : (
                item.name
              )
            }
            text={item.line}
            links={item.evidence ? [item.evidence] : []}
          />
        ) : (
          <LinkRow
            key={item.name}
            href={item.href}
            meta={item.meta}
            title={item.name}
            text={item.line}
          />
        ),
      )}
    </div>
  );
}

/** A case study pairs its text and figure. The middle record reverses the order. */
function Record({
  id,
  part,
  flip,
  status,
  title,
  story,
  points,
  extra,
  figure,
}: {
  id: string;
  part: 0 | 1 | 2;
  flip?: boolean;
  status: StatusData;
  title: string;
  story: string;
  points: readonly string[];
  extra: ReactNode;
  figure: ReactNode;
}) {
  return (
    <article id={id} className={`hm-record${flip ? " hm-record--flip" : ""}`}>
      <div className="hm-record-text">
        <div className="hm-chapter">
          <span className="hm-label hm-section-index">
            {hero.previews[part].label}
          </span>
        </div>
        <Status status={status} />
        <h3 className="hm-h3">{title}</h3>
        <p className="hm-body">{story}</p>
        {points.map((point) => (
          <p key={point} className="hm-body">
            {point}
          </p>
        ))}
        {extra}
      </div>
      <div className="hm-record-figure">{figure}</div>
    </article>
  );
}

/** Three isometric marks echo the cube in the introduction. */
function WorkGlyph({ index }: { index: number }) {
  function block(
    x: number,
    y: number,
    w: number,
    h: number,
    highlight = false,
  ) {
    return (
      <g transform={`translate(${x} ${y})`}>
        <path
          d={`M0 0 l${w} ${w / 2} v${h} l${-w} ${w / 2} l${-w} ${-w / 2} v${-h} z`}
          fill={highlight ? "#afeddc" : "#f7fafb"}
        />
        <path
          d={`M0 ${w} l${w} ${-w / 2} v${h} l${-w} ${w / 2} z`}
          fill={highlight ? "#3ebca4" : "#b8c7ce"}
        />
        <path d={`M${-w} ${w / 2} l${w} ${w / 2} v${h}`} fill="none" />
      </g>
    );
  }
  return (
    <svg
      width="38"
      height="38"
      viewBox="0 0 40 40"
      stroke="currentColor"
      strokeLinejoin="round"
      strokeWidth="1.1"
      aria-hidden="true"
    >
      {index === 0 ? (
        <>
          {block(20, 18, 16, 4)}
          {block(20, 10, 16, 4)}
          {block(20, 2, 16, 4, true)}
        </>
      ) : index === 1 ? (
        <>
          {block(20, 3, 9, 10)}
          {block(10, 14, 9, 10, true)}
          {block(30, 14, 9, 10)}
        </>
      ) : (
        <>
          {block(31, 2, 7, 19, true)}
          {block(20, 13, 7, 13)}
          {block(9, 24, 7, 7)}
        </>
      )}
    </svg>
  );
}

export default function Home() {
  const { featured, mcp, harness } = work;
  const [workSection, backgroundSection, latestSection, projectsSection] =
    sections;

  return (
    <>
      <RouteJsonLd path="/" />

      <div className="hm-wrap hm-opening">
        <section className="hm-introduction" aria-labelledby="introduction">
          <div className="hm-statement">
            <h1 id="introduction" className="hm-h1">
              {hero.punchline.match(/[^.]+\. ?/g)?.map((sentence) => (
                <span key={sentence}>{sentence}</span>
              ))}
            </h1>
            <p className="hm-body">
              <Text segments={hero.lead} />
            </p>
            <div className="hm-intro-links">
              <a href="#selected">
                {hero.action} <span aria-hidden="true">↓</span>
              </a>
              <a href={links.linkedin}>
                {muditaStudy.contact} <span aria-hidden="true">↗</span>
              </a>
              <a href={links.agentExperience}>
                {hero.guide} <span aria-hidden="true">↗</span>
              </a>
            </div>
          </div>
          <Image
            className="hm-art"
            src="/images/breakpoint-cube.svg"
            width={600}
            height={396}
            alt=""
            priority
          />
        </section>
        <nav
          className="hm-selected"
          id="selected"
          aria-labelledby="selection-title"
        >
          <h2 id="selection-title">{hero.selected}</h2>
          <div className="hm-stories">
            {hero.previews.map((preview, index) => (
              <a
                key={preview.title}
                className="hm-story"
                href={`/#${[featured, mcp, harness][index].id}`}
              >
                <span className="hm-story-meta hm-label">
                  <WorkGlyph index={index} />
                  {preview.company}
                  <span className="hm-story-arrow" aria-hidden="true">
                    ↘
                  </span>
                </span>
                <strong>{preview.title}</strong>
                <span className="hm-story-summary">{preview.summary}</span>
              </a>
            ))}
          </div>
        </nav>
      </div>

      <Section
        id={workSection.id}
        index="01"
        label={work.label}
        title={work.title}
        link={{ label: work.allLink, href: links.firecrawlPullRequests }}
      >
        <div className="hm-records">
          <Record
            id={featured.id}
            part={0}
            status={featured.status}
            title={featured.title}
            story={featured.story}
            points={featured.points}
            extra={
              <>
                <ArrowLink href={links.muditaStudy}>
                  {muditaStudy.read}
                </ArrowLink>
                <Chips links={featured.evidence} />
              </>
            }
            figure={<FigurePlayer kind="flow" diagram={featured.diagram} />}
          />
          <Record
            id={mcp.id}
            part={1}
            flip
            status={mcp.status}
            title={mcp.title}
            story={mcp.story}
            points={mcp.points}
            extra={
              <>
                <BeforeAfterChart
                  label={mcp.chart.label}
                  keys={mcp.chart.keys}
                  metrics={mcp.chart.metrics}
                />
                <Chips links={prChips(mcp.prs)} />
              </>
            }
            figure={<FigurePlayer kind="ba" diagram={mcp.diagram} />}
          />
          <Record
            id={harness.id}
            part={2}
            status={harness.status}
            title={harness.title}
            story={harness.story}
            points={harness.points}
            extra={
              <MeasuresChart
                label={harness.measures.label}
                groups={harness.measures.groups}
              />
            }
            figure={<FigurePlayer kind="loop" diagram={harness.diagram} />}
          />
        </div>
      </Section>

      <Section
        id={backgroundSection.id}
        index="02"
        label={background.label}
        title={background.title}
      >
        <Background
          axis={background.axis}
          roles={background.roles}
          areas={background.areas}
          timelineDesc={background.timelineDesc}
        />
      </Section>

      <Section
        id={latestSection.id}
        index="03"
        label={latest.label}
        title={latest.title}
        link={{ label: "agentexperience.tech", href: links.agentExperience }}
      >
        <div className="hm-rows">
          {latest.items.map((item) => (
            <LinkRow
              key={item.href}
              href={item.href}
              meta={item.date}
              title={item.title}
            />
          ))}
        </div>
      </Section>

      <Section
        id={projectsSection.id}
        index="04"
        label={projects.label}
        title={projects.title}
        link={{ label: projects.allLink, href: links.github }}
      >
        <ProjectRows items={projects.side} />
      </Section>

      <section id="full-record" className="hm-wrap hm-closing-wrap">
        <div className="hm-closing hm-ink">
          <div className="hm-closing-title">
            <span className="hm-label">{closing.label}</span>
            <h2 className="hm-h2">{closing.title}</h2>
          </div>
          <div className="hm-closing-actions">
            <a className="hm-btn hm-btn--paper" href={links.resume}>
              {closing.action} <span aria-hidden="true">→</span>
            </a>
            <div className="hm-ink-links">
              {closing.links.map((link) => (
                <a key={link.href} className="hm-ink-link" href={link.href}>
                  {link.label} <span aria-hidden="true">↗</span>
                </a>
              ))}
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
