import type { ReactNode } from "react";
import type { ExternalLink, Status as StatusData } from "@/content/site";

/** C4: a date alone, shipped (graphite dot) or a past role (ring) */
export function Status({ status }: { status: StatusData }) {
  return (
    <span className="hm-status hm-label" data-kind={status.kind}>
      {status.kind === "date" ? null : (
        <span className="hm-status-dot" aria-hidden="true" />
      )}
      {status.text}
    </span>
  );
}

const external = (href: string) => href.startsWith("https://");
const pullRequest = (href: string) => /\/pull\/\d+$/.test(href);

/** C3: an evidence chip, 32px visible inside a 44px target */
export function Chip({ link }: { link: ExternalLink }) {
  return (
    <a className="hm-chip" href={link.href}>
      <span className="hm-chip-face">
        {pullRequest(link.href) ? (
          <span className="hm-chip-merged" aria-hidden="true">
            ●
          </span>
        ) : null}
        {link.label}
        <span className="hm-muted" aria-hidden="true">
          {external(link.href) ? "↗" : "→"}
        </span>
      </span>
    </a>
  );
}

export function Chips({ links }: { links: readonly ExternalLink[] }) {
  if (links.length === 0) return null;
  return (
    <div className="hm-chips">
      {links.map((link) => (
        <Chip key={link.href} link={link} />
      ))}
    </div>
  );
}

/** C2: an arrow link with a 44px target */
export function ArrowLink({
  href,
  children,
  arrow,
}: {
  href: string;
  children: ReactNode;
  arrow?: string;
}) {
  return (
    <a className="hm-arrow-link" href={href}>
      {children}
      <span aria-hidden="true">{arrow ?? (external(href) ? "↗" : "→")}</span>
    </a>
  );
}

/** C9: mono index and label, an optional quiet link, the h2 */
export function SectionHead({
  index,
  label,
  title,
  link,
}: {
  index: string;
  label: string;
  title: string;
  link?: ExternalLink;
}) {
  return (
    <div className="hm-section-head">
      <div className="hm-section-bar hm-label">
        <span className="hm-section-index">
          {index} · {label}
        </span>
        {link ? (
          <a className="hm-quiet" href={link.href}>
            {link.label} <span aria-hidden="true">↗</span>
          </a>
        ) : null}
      </div>
      <h2 className="hm-h2">{title}</h2>
    </div>
  );
}

/** A home section: C9 head, then its content, on the one column */
export function Section({
  id,
  index,
  label,
  title,
  link,
  children,
}: {
  id: string;
  index: string;
  label: string;
  title: string;
  link?: ExternalLink;
  children: ReactNode;
}) {
  return (
    <section id={id} className="hm-wrap hm-section">
      <SectionHead index={index} label={label} title={title} link={link} />
      {children}
    </section>
  );
}

/** C8: a row that is one link */
export function LinkRow({
  href,
  meta,
  title,
  text,
  kind,
}: {
  href: string;
  meta?: string;
  title: string;
  text?: string;
  kind?: string;
}) {
  return (
    <a
      className={`hm-row hm-row--link${kind ? " hm-row--writing" : ""}`}
      href={href}
    >
      <span className="hm-row-meta">{meta}</span>
      <span className="hm-row-body">
        <span className="hm-row-title">{title}</span>
        {text ? <span className="hm-row-text"> {text}</span> : null}
      </span>
      {kind ? (
        <span className="hm-micro hm-muted hm-row-kind">{kind}</span>
      ) : null}
      <span className="hm-arw" aria-hidden="true">
        ↗
      </span>
    </a>
  );
}

/** C8: a row whose right slot holds evidence chips */
export function EvidenceRow({
  meta,
  title,
  text,
  links,
}: {
  meta?: string;
  title: ReactNode;
  text: string;
  links: readonly ExternalLink[];
}) {
  return (
    <div className="hm-row">
      <span className="hm-row-meta">{meta}</span>
      <span className="hm-row-body">
        <span className="hm-row-title">{title}</span>
        <span className="hm-row-text"> {text}</span>
      </span>
      <span className="hm-row-end">
        {links.map((link) => (
          <Chip key={link.href} link={link} />
        ))}
      </span>
    </div>
  );
}

/** C18: the map in miniature, with one record's part lit; the tests box the whole path */
export function PathMark({ part }: { part: 0 | 1 | 2 }) {
  const box = (on: boolean) => (
    <span className="hm-zoom-box" data-on={on ? "" : undefined} />
  );
  const line = <span className="hm-zoom-line" />;
  return (
    <span className="hm-zoom" aria-hidden="true">
      {box(false)}
      {line}
      {part === 2 ? (
        <span className="hm-zoom-zone">
          {box(false)}
          {line}
          {box(false)}
          {line}
          {box(false)}
        </span>
      ) : (
        <>
          {box(part === 0)}
          {line}
          {box(part === 1)}
          {line}
          {box(false)}
        </>
      )}
    </span>
  );
}
