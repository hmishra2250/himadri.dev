import type { Metadata } from "next";
import Link from "next/link";
import {
  ArrowLink,
  CaseDecisions,
  FigurePlayer,
  Section,
  Status,
} from "@/components/ds";
import { RouteJsonLd } from "@/components/seo/RouteJsonLd";
import { links, muditaStudy as study, work } from "@/content/site";
import { buildPageMetadata } from "@/lib/seo";

export const dynamic = "error";
export const metadata: Metadata = buildPageMetadata("/work/mudita");

export default function MuditaPage() {
  return (
    <>
      <RouteJsonLd path="/work/mudita" />
      <article>
        <header className="hm-wrap hm-case-hero">
          <ArrowLink href="/#selected" arrow="←">
            {study.back}
          </ArrowLink>
          <Status status={work.featured.status} />
          <h1 className="hm-h1">{study.title}</h1>
          <p className="hm-lead">{study.lead}</p>
          <div className="hm-case-actions">
            <a className="hm-btn" href={links.linkedin}>
              {study.contact} <span aria-hidden="true">↗</span>
            </a>
          </div>
          <dl className="hm-case-facts">
            {study.facts.map((fact) => (
              <div key={fact.label}>
                <dt className="hm-label hm-muted">{fact.label}</dt>
                <dd>{fact.value}</dd>
              </div>
            ))}
          </dl>
        </header>

        <Section
          id="portfolio-decisions"
          index="01"
          label={study.portfolio.label}
          title={study.portfolio.title}
        >
          <p className="hm-lead hm-case-intro">{study.portfolio.intro}</p>
          <CaseDecisions items={study.portfolio.decisions} />
        </Section>

        <Section
          id="development-review"
          index="02"
          label={study.review.label}
          title={study.review.title}
        >
          <div className="hm-record">
            <div className="hm-record-text">
              <p className="hm-body">{study.review.story}</p>
              {study.review.points.map((point) => (
                <p className="hm-body" key={point}>
                  {point}
                </p>
              ))}
            </div>
            <div className="hm-record-figure">
              <FigurePlayer kind="flow" diagram={work.featured.diagram} />
            </div>
          </div>
        </Section>

        <section className="hm-wrap hm-closing-wrap">
          <div className="hm-closing hm-ink">
            <div className="hm-closing-title">
              <span className="hm-label">{study.closing.label}</span>
              <h2 className="hm-h2">{study.closing.title}</h2>
              <p className="hm-body">{study.closing.line}</p>
            </div>
            <div className="hm-closing-actions">
              <a className="hm-btn hm-btn--bright" href={links.linkedin}>
                {study.contact} <span aria-hidden="true">↗</span>
              </a>
              <Link className="hm-ink-link" href="/#selected">
                {study.back} <span aria-hidden="true">→</span>
              </Link>
            </div>
          </div>
        </section>
      </article>
    </>
  );
}
