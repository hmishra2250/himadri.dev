"use client";

import { useRef, type CSSProperties } from "react";
import type { BeforeAfterMetric, MeasureGroup } from "@/content/site";
import { pullRequestUrl } from "@/content/site";
import { useGrowOnce } from "./hooks";
import { Chip } from "./primitives";

const bar = (value: number) => ({ "--v": value }) as CSSProperties;

/** C14: scaled quantities and a separate, qualified study outcome. */
export function BeforeAfterChart({
  label,
  keys,
  metrics,
  emphasis,
}: {
  label: string;
  keys: { before: string; after: string };
  metrics: readonly BeforeAfterMetric[];
  /** Which state a figure beside it shows; the other dims. Both full when unset */
  emphasis?: "before" | "after";
}) {
  const ref = useRef<HTMLElement>(null);
  const phase = useGrowOnce(ref);
  return (
    <figure
      ref={ref}
      className="hm-chart"
      data-armed={phase === "armed" ? "" : undefined}
    >
      <figcaption className="hm-label hm-muted">{label}</figcaption>
      {metrics.map((metric) => (
        <div key={metric.name} className="hm-metric">
          {metric.display === "outcome" ? (
            <div className="hm-metric-outcome">
              <strong>{metric.name.split(" · ")[0]}</strong>
              <span className="hm-outcome-value">{metric.after.text}</span>
              <span className="hm-outcome-note">
                {metric.name.split(" · ").slice(1).join(" · ")}
              </span>
            </div>
          ) : (
            <>
              <strong className="hm-metric-head">{metric.name}</strong>
              {(["before", "after"] as const).map((state) => (
                <div
                  key={state}
                  className="hm-bar-row"
                  data-dim={emphasis && emphasis !== state ? "" : undefined}
                >
                  <span className="hm-bar-label">{keys[state]}</span>
                  <span className={`hm-bar-value hm-bar-value--${state}`}>
                    {metric[state].text}
                  </span>
                  <div className="hm-bar-track" aria-hidden="true">
                    <div
                      className={`hm-bar${state === "before" ? " hm-bar--before" : ""}`}
                      style={bar(metric[state].value)}
                    />
                  </div>
                </div>
              ))}
            </>
          )}
        </div>
      ))}
    </figure>
  );
}

/** C14: measurements from pull requests, a chip per group and a bar per condition. */
export function MeasuresChart({
  label,
  groups,
}: {
  label: string;
  groups: readonly MeasureGroup[];
}) {
  const ref = useRef<HTMLElement>(null);
  const phase = useGrowOnce(ref);
  return (
    <figure
      ref={ref}
      className="hm-chart hm-chart--groups"
      data-armed={phase === "armed" ? "" : undefined}
    >
      <figcaption className="hm-label hm-muted">{label}</figcaption>
      {groups.map((group) => (
        <div key={group.title} className="hm-metric">
          <div className="hm-metric-head">
            <span>{group.title}</span>
            <Chip
              link={{
                label: `${group.pr.repo} #${group.pr.number}`,
                href: pullRequestUrl(group.pr),
              }}
            />
          </div>
          {group.rows.map((row) => (
            <div key={row.label} className="hm-bar-row hm-bar-row--labelled">
              <span className="hm-bar-label">{row.label}</span>
              <span className="hm-bar-value hm-bar-value--right">
                {row.text}
              </span>
              <div className="hm-bar-track" aria-hidden="true">
                <div className="hm-bar" style={bar(row.value)} />
              </div>
            </div>
          ))}
        </div>
      ))}
    </figure>
  );
}
