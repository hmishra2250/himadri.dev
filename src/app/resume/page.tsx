import type { Metadata } from "next";
import { DocumentPages } from "@/components/ds";
import { RouteJsonLd } from "@/components/seo/RouteJsonLd";
import { TrackedAnchor } from "@/components/ui/TrackedLink";
import { resumePage } from "@/content/site";
import { cvDocument, resumeDocument } from "@/content/resume";
import { buildPageMetadata } from "@/lib/seo";

export const metadata: Metadata = buildPageMetadata("/resume");

export default function ResumePage() {
  const { homeCard } = resumePage;
  return (
    <>
      <RouteJsonLd path="/resume" />
      <section className="hm-wrap hm-resume" aria-labelledby="resume-title">
        <div className="hm-resume-head">
          <div className="hm-stack">
            <span className="hm-label hm-section-index">
              {resumePage.label}
            </span>
            <h1 id="resume-title" className="hm-h1">
              {resumePage.title}
            </h1>
          </div>
          <div className="hm-resume-actions">
            <TrackedAnchor
              className="hm-btn"
              href={resumeDocument.pdf}
              download={resumeDocument.download}
              eventName="resume_download_clicked"
              eventParams={{ source_section: "resume_page" }}
            >
              {resumePage.download} <span aria-hidden="true">↓</span>
            </TrackedAnchor>
            <TrackedAnchor
              className="hm-quiet"
              href={cvDocument.pdf}
              download={cvDocument.download}
              eventName="resume_download_clicked"
              eventParams={{ source_section: "resume_page_cv" }}
            >
              {resumePage.cv} <span aria-hidden="true">↓</span>
            </TrackedAnchor>
          </div>
        </div>
        <div className="hm-resume-grid">
          <DocumentPages
            label={resumeDocument.label}
            href={resumeDocument.pdf}
            preview={resumePage.preview}
            pages={resumeDocument.pages}
          />
          <aside className="hm-glance">
            <span className="hm-label hm-muted">{resumePage.glanceLabel}</span>
            <ol className="hm-roles">
              {resumePage.roles.map((role) => (
                <li
                  key={role.title}
                  className="hm-role"
                  data-current={role.current ? "" : undefined}
                >
                  <b>{role.title}</b>
                  <span className="hm-mono">{role.dates}</span>
                </li>
              ))}
            </ol>
            <a className="hm-card hm-lift" href={homeCard.href}>
              <span className="hm-label hm-muted">{homeCard.label}</span>
              <span className="hm-title">{homeCard.title}</span>
              <span className="hm-card-line">
                {homeCard.line}{" "}
                <span className="hm-arw" aria-hidden="true">
                  →
                </span>
              </span>
            </a>
          </aside>
        </div>
      </section>
    </>
  );
}
