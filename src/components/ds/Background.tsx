"use client";

import { useState, type CSSProperties } from "react";
import type { Area, Role } from "@/content/site";

/**
 * C15, a timeline drawn to scale, and the C7 capability tiles. Choosing a
 * tile lights the years it covers; the selection stays until another tile
 * is chosen.
 */

/** A month as a fraction of a year: "2018-07" is 2018.5 at its start */
const at = (month: string, end = false) => {
  const [year, m] = month.split("-").map(Number);
  return year + (m - (end ? 0 : 1)) / 12;
};

export function Background({
  axis,
  roles,
  areas,
  timelineDesc,
  areasLabel,
}: {
  axis: { from: number; to: number; ticks: number[] };
  roles: readonly Role[];
  areas: readonly Area[];
  timelineDesc: string;
  /** A label over the tiles, when the section needs one */
  areasLabel?: string;
}) {
  const [selected, setSelected] = useState(0);
  const lit = new Set(areas[selected]?.roles ?? []);
  const span = axis.to - axis.from;
  const x = (year: number) => ((year - axis.from) / span) * 100;
  const place = (role: Role) => {
    const left = x(at(role.from));
    const right = role.to ? x(at(role.to, true)) : 100;
    return { left, width: right - left };
  };
  const position = (left: number, width?: number): CSSProperties => ({
    left: `${left}%`,
    ...(width === undefined ? {} : { width: `${width}%` }),
  });

  const main = roles
    .map((role, i) => ({ role, i, ...place(role) }))
    .filter(({ role }) => role.lane === 0);
  const lane = roles
    .map((role, i) => ({ role, i, ...place(role) }))
    .filter(({ role }) => role.lane === 1);
  const ongoing = main.find(({ role }) => !role.to);
  const ticks = [...new Set(roles.map((role) => x(at(role.from))))];

  return (
    <div className="hm-background">
      <div className="hm-timeline" role="img" aria-label={timelineDesc}>
        <div className="hm-tl-row hm-tl-row--label">
          {ongoing ? (
            <span className="hm-ml hm-tl-note" style={{ right: 0 }}>
              {ongoing.role.name} ↓
            </span>
          ) : null}
        </div>
        <div className="hm-tl-row hm-tl-row--main">
          <span className="hm-tl-track" aria-hidden="true" />
          {main.map(({ role, i, left, width }) => (
            <span
              key={role.name}
              className="hm-seg"
              data-lit={lit.has(i) ? "" : undefined}
              style={position(left, width)}
            >
              {role.to ? (
                <span className={width < 10 ? "hm-tl-wide" : undefined}>
                  {role.short ?? role.name}
                </span>
              ) : null}
            </span>
          ))}
        </div>
        <div className="hm-tl-row hm-tl-row--lane">
          {lane.map(({ role, i, left, width }) => (
            <span key={role.name}>
              <span
                className="hm-seg hm-seg--thin"
                data-lit={lit.has(i) ? "" : undefined}
                style={position(left, width)}
              />
              <span
                className="hm-ml hm-tl-note"
                style={{ right: `calc(${100 - left}% + 8px)` }}
              >
                {role.name} →
              </span>
            </span>
          ))}
        </div>
        <div className="hm-tl-row hm-tl-row--axis" aria-hidden="true">
          {ticks.map((tick) => (
            <span key={tick} className="hm-tick" style={position(tick)} />
          ))}
          {axis.ticks.map((year, i) => (
            <span
              key={year}
              className={`hm-year${i === 0 ? " hm-year--start" : ""}`}
              style={position(x(year))}
            >
              {year}
            </span>
          ))}
        </div>
      </div>
      <div className="hm-background-areas">
        {areasLabel ? (
          <span className="hm-label hm-muted">{areasLabel}</span>
        ) : null}
        <div className="hm-tiles">
          {areas.map((area, i) => (
            <button
              key={area.label}
              type="button"
              className="hm-tile hm-lift"
              aria-pressed={i === selected}
              onClick={() => setSelected(i)}
            >
              <span className="hm-label">{area.label}</span>
              <span className="hm-caption-text">{area.text}</span>
              <span className="hm-mono">{area.meta}</span>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
