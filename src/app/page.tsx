import type { Metadata } from "next";
import Image from "next/image";
import {
  ArrowLink,
  Background,
  Chips,
  EvidenceRow,
  FigurePlayer,
  HeroFigure,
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
  projects,
  pullRequestUrl,
  sections,
  work,
  type OneLiner,
  type PullRequest,
  type Segment,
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

export default function Home() {
  const { featured, mcp, harness } = work;
  const [workSection, backgroundSection, latestSection, projectsSection] =
    sections;

  return (
    <>
      <RouteJsonLd path="/" />

      <section className="hm-wrap hm-hero">
        <HeroFigure
          index={hero.index}
          forms={{
            flow: featured.diagram,
            ba: mcp.diagram,
            loop: harness.diagram,
          }}
          words={hero.figure}
        >
          <div className="hm-hero-text">
            <div className="hm-identity">
              <Image
                src="/images/himadri-portrait.png"
                alt={hero.name}
                width={96}
                height={96}
                priority
              />
              <div>
                <span className="hm-identity-name">{hero.name}</span>
                <span className="hm-identity-role hm-label">
                  {hero.role}, 8+ years · {hero.location}
                </span>
              </div>
            </div>
            <h1 className="hm-h1">{hero.punchline}</h1>
            <div className="hm-hero-copy">
              <p className="hm-lead">
                <Text segments={hero.lead} />
              </p>
              <p className="hm-proof-line">
                <Text segments={hero.latest} />
              </p>
            </div>
            <div>
              <a className="hm-btn" href={`#${workSection.id}`}>
                {hero.action} <span aria-hidden="true">↓</span>
              </a>
            </div>
          </div>
        </HeroFigure>
      </section>

      <Section
        id={workSection.id}
        index="01"
        label={work.label}
        title={work.title}
        link={{ label: work.allLink, href: links.firecrawlPullRequests }}
      >
        <div className="hm-records">
          <article id={featured.id} className="hm-record">
            <div className="hm-record-text">
              <Status status={featured.status} />
              <h3 className="hm-h3">{featured.title}</h3>
              <p className="hm-body">{featured.story}</p>
              {featured.points.map((point) => (
                <p key={point} className="hm-body">
                  {point}
                </p>
              ))}
              <Chips links={featured.evidence} />
            </div>
            <div className="hm-record-figure">
              <FigurePlayer kind="flow" diagram={featured.diagram} />
            </div>
          </article>

          <article id={mcp.id} className="hm-record">
            <div className="hm-record-text">
              <Status status={mcp.status} />
              <h3 className="hm-h3">{mcp.title}</h3>
              <p className="hm-body">{mcp.story}</p>
              {mcp.points.map((point) => (
                <p key={point} className="hm-body">
                  {point}
                </p>
              ))}
              <Chips links={prChips(mcp.prs)} />
            </div>
            <div className="hm-record-figure">
              <FigurePlayer kind="ba" diagram={mcp.diagram} chart={mcp.chart} />
            </div>
          </article>

          <article id={harness.id} className="hm-record">
            <div className="hm-record-text">
              <Status status={harness.status} />
              <h3 className="hm-h3">{harness.title}</h3>
              <p className="hm-body">{harness.story}</p>
              {harness.points.map((point) => (
                <p key={point} className="hm-body">
                  {point}
                </p>
              ))}
              <Chips links={prChips(harness.prs)} />
            </div>
            <div className="hm-record-figure">
              <FigurePlayer kind="loop" diagram={harness.diagram} />
              <MeasuresChart
                label={harness.measures.label}
                groups={harness.measures.groups}
              />
            </div>
          </article>

          <div>
            <div className="hm-rows-label hm-label">{work.alsoLabel}</div>
            {work.also.map((row) => (
              <EvidenceRow
                key={row.title}
                meta={row.meta}
                title={row.title}
                text={row.text}
                links={row.links}
              />
            ))}
          </div>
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
          areasLabel={background.areasLabel}
        />
        <ArrowLink href={links.resume}>{background.resumeLink}</ArrowLink>
      </Section>

      <Section
        id={latestSection.id}
        index="03"
        label={latest.label}
        title={latest.title}
        link={{ label: "agentexperience.tech", href: links.agentExperience }}
      >
        <div className="hm-split">
          <div className="hm-stack">
            <p className="hm-body">{latest.intro}</p>
            <ul className="hm-link-list">
              {latest.more.map((link) => (
                <li key={link.href}>
                  <ArrowLink href={link.href}>{link.label}</ArrowLink>
                </li>
              ))}
            </ul>
          </div>
          <div className="hm-rows">
            {latest.items.map((item) => (
              <LinkRow
                key={item.href}
                href={item.href}
                meta={item.date}
                title={item.title}
                kind={item.kind}
              />
            ))}
          </div>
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

      <section className="hm-wrap hm-closing-wrap">
        <div className="hm-closing hm-ink">
          <div className="hm-closing-title">
            <span className="hm-label">{closing.label}</span>
            <h2 className="hm-h2">{closing.title}</h2>
          </div>
          <div className="hm-closing-actions">
            <a className="hm-btn hm-btn--bright" href={links.resume}>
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
