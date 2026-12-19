"use client";

import { useId, useState, type CSSProperties } from "react";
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
  const timelineId = useId();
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

  return (
    <div className="hm-background">
      <div
        className="hm-timeline"
        id={timelineId}
        role="img"
        aria-label={timelineDesc}
      >
        <div className="hm-tl-axis" aria-hidden="true">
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
        {roles.map((role, i) => {
          const { left, width } = place(role);
          return (
            <div
              key={role.name}
              className="hm-tl-role"
              data-lit={lit.has(i) ? "" : undefined}
              aria-hidden="true"
              title={`${role.name} · ${role.from}${role.to ? " to " + role.to : " →"}`}
            >
              <span className="hm-tl-name">{role.name}</span>
              <span className="hm-tl-plot">
                {axis.ticks.map((year) => (
                  <span
                    key={year}
                    className="hm-tl-grid"
                    style={position(x(year))}
                  />
                ))}
                <span
                  className="hm-seg"
                  data-lit={lit.has(i) ? "" : undefined}
                  style={position(left, width)}
                />
              </span>
            </div>
          );
        })}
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
              aria-controls={timelineId}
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
