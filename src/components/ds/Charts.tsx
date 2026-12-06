"use client";

import { useRef, type CSSProperties } from "react";
import type { BeforeAfterMetric, MeasureGroup } from "@/content/site";
import { pullRequestUrl } from "@/content/site";
import { useGrowOnce } from "./hooks";
import { Chip } from "./primitives";

const bar = (value: number) => ({ "--v": value }) as CSSProperties;

/** C14: two bars per metric, before in amber and after in cobalt. */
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
  const ref = useRef<HTMLDivElement>(null);
  const phase = useGrowOnce(ref);
  return (
    <div
      ref={ref}
      className="hm-chart"
      data-armed={phase === "armed" ? "" : undefined}
    >
      <span className="hm-label hm-muted">{label}</span>
      {metrics.map((metric) => (
        <div key={metric.name} className="hm-metric">
          <span className="hm-metric-head">{metric.name}</span>
          {(["before", "after"] as const).map((state) => (
            <div
              key={state}
              className="hm-bar-row"
              data-dim={emphasis && emphasis !== state ? "" : undefined}
            >
              <span className="hm-micro hm-muted">{keys[state]}</span>
              <div className="hm-bar-track">
                <div
                  className={`hm-bar${state === "before" ? " hm-bar--before" : ""}`}
                  style={bar(metric[state].value)}
                />
              </div>
              <span className={`hm-bar-value hm-bar-value--${state}`}>
                {metric[state].text}
              </span>
            </div>
          ))}
        </div>
      ))}
    </div>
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
  const ref = useRef<HTMLDivElement>(null);
  const phase = useGrowOnce(ref);
  return (
    <div
      ref={ref}
      className="hm-chart hm-chart--groups"
      data-armed={phase === "armed" ? "" : undefined}
    >
      <span className="hm-label hm-muted">{label}</span>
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
              <div className="hm-bar-track">
                <div className="hm-bar" style={bar(row.value)} />
              </div>
              <span className="hm-bar-value hm-bar-value--right">
                {row.text}
              </span>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}
