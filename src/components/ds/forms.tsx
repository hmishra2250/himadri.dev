import type { ReactNode } from "react";
import type {
  BeforeAfterDiagram,
  CodingAgentDiagram,
  DiagramNode,
  LoopDiagram,
} from "@/content/site";

export type StepState = "lit" | "act" | "next";
export const nodeState = (i: number, k: number, n: number): StepState =>
  k >= n || i < k ? "lit" : i === k ? "act" : "next";
type Playback<T> = { diagram: T; k: number; playing: boolean };
type Point = [number, number];

// Separate projections keep the same steps, captions and controls at both widths.
// All paths end just outside their destination. The marker tip is the reference point.
function Drawing({
  id,
  diagram,
  compact,
  height,
  children,
}: {
  id: string;
  diagram: { label: string; desc: string };
  compact: boolean;
  height: number;
  children: ReactNode;
}) {
  const slug = compact ? id + "-compact" : id;
  return (
    <svg
      className={compact ? "hm-drawing hm-drawing--compact" : "hm-drawing"}
      viewBox={`0 0 ${compact ? 320 : 664} ${height}`}
      role="img"
      aria-labelledby={`${slug}-title ${slug}-desc`}
    >
      <title id={slug + "-title"}>{diagram.label}</title>
      <desc id={slug + "-desc"}>{diagram.desc}</desc>
      <defs>
        {(["normal", "active", "before"] as const).map((tone) => (
          <marker
            key={tone}
            id={slug + "-" + tone}
            markerWidth="8"
            markerHeight="8"
            markerUnits="userSpaceOnUse"
            refX="8"
            refY="4"
            orient="auto"
          >
            <path className={"hm-tip hm-tip--" + tone} d="M0 0 L8 4 L0 8 Z" />
          </marker>
        ))}
      </defs>
      {children}
    </svg>
  );
}

function Link({
  id,
  compact,
  d,
  state,
  playing,
  feedback = false,
  before = false,
}: {
  id: string;
  compact: boolean;
  d: string;
  state: StepState;
  playing: boolean;
  feedback?: boolean;
  before?: boolean;
}) {
  const tone = before ? "before" : state === "act" ? "active" : "normal";
  return (
    <path
      className="hm-route"
      data-state={state}
      data-tone={tone}
      data-feedback={feedback || undefined}
      data-running={(playing && state === "act") || undefined}
      d={d}
      markerEnd={`url(#${id}${compact ? "-compact" : ""}-${tone})`}
    />
  );
}

function Stage({
  node,
  at: [x, y],
  w,
  h,
  state,
  step,
  kind = "process",
}: {
  node: DiagramNode;
  at: Point;
  w: number;
  h: number;
  state: StepState;
  step?: number;
  kind?: "process" | "boundary" | "outcome" | "before" | "input";
}) {
  const cx = x + w / 2,
    cy = y + h / 2;
  return (
    <g className="hm-stage" data-state={state} data-kind={kind}>
      <rect
        x={x}
        y={y}
        width={w}
        height={h}
        rx={kind === "boundary" ? 20 : 8}
      />
      {step !== undefined ? (
        <text x={cx} y={cy - (node.sub ? 20 : 8)} className="hm-stage-no">
          {String(step + 1).padStart(2, "0")}
        </text>
      ) : null}
      <text
        className="hm-stage-title"
        x={cx}
        y={cy + (step !== undefined ? (node.sub ? 4 : 14) : node.sub ? -4 : 5)}
      >
        {node.name}
      </text>
      {node.sub?.map((line, i) => (
        <text
          key={line}
          className="hm-stage-sub"
          x={cx}
          y={cy + (step === undefined ? 16 : 24) + i * 16}
        >
          {line}
        </text>
      ))}
    </g>
  );
}

function Note({
  x,
  y,
  children,
  anchor = "middle",
}: {
  x: number;
  y: number;
  children: ReactNode;
  anchor?: "middle" | "start" | "end";
}) {
  return (
    <text className="hm-route-note" x={x} y={y} textAnchor={anchor}>
      {children}
    </text>
  );
}

const wideStations: Point[] = [
  [4, 44],
  [244, 44],
  [484, 44],
  [484, 244],
  [244, 244],
  [4, 244],
];
const narrowFlow: Point[] = [
  [48, 4],
  [48, 128],
  [48, 248],
  [48, 368],
  [48, 480],
  [48, 592],
];
const wideLoop: Point[] = [
  [4, 44],
  [244, 44],
  [484, 44],
  [484, 200],
  [244, 200],
  [4, 200],
];
const narrowLoop: Point[] = [
  [4, 44],
  [172, 44],
  [172, 164],
  [172, 284],
  [4, 284],
  [4, 164],
];

export function FlowForm({
  diagram,
  k,
  playing,
}: Playback<CodingAgentDiagram>) {
  const { nodes, edges } = diagram;
  return [false, true].map((compact) => {
    const id = "ticket-review";
    const state = (i: number) => nodeState(i, k, nodes.length);
    const route = (
      i: number,
      wide: string,
      narrow: string,
      feedback = false,
    ) => (
      <Link
        {...{ id, compact, playing, feedback }}
        state={state(i)}
        d={compact ? narrow : wide}
      />
    );
    return (
      <Drawing
        key={id + compact}
        {...{ id, compact, diagram }}
        height={compact ? 716 : 344}
      >
        <rect
          className="hm-enclosure"
          x={compact ? 32 : 228}
          y={compact ? 92 : 4}
          width={compact ? 264 : 432}
          height={compact ? 248 : 144}
          rx="8"
        />
        <Note x={compact ? 48 : 244} y={compact ? 116 : 28} anchor="start">
          {diagram.zone}
        </Note>
        {route(1, "M180 88 H240", "M216 84 V124")}
        {route(2, "M420 72 H480", "M112 208 V244")}
        {route(2, "M484 104 H424", "M176 248 V212", true)}
        {route(3, "M564 132 V240", "M156 328 V364")}
        {route(4, "M484 288 H424", "M156 448 V476")}
        {route(5, "M244 288 H184", "M156 560 V588")}
        {route(
          5,
          "M92 244 V200 Q92 192 100 192 H324 Q332 192 332 184 V136",
          "M156 672 V696 Q156 704 148 704 H16 Q8 704 8 696 V176 Q8 168 16 168 H44",
          true,
        )}
        {compact ? (
          <>
            <Note x={188} y={232} anchor="start">
              {edges.revise}
            </Note>
            <Note x={168} y={360} anchor="start">
              {edges.patch}
            </Note>
            <Note x={168} y={468} anchor="start">
              {edges.pass}
            </Note>
            <Note x={24} y={696} anchor="start">
              {edges.reply}
            </Note>
          </>
        ) : (
          <>
            <Note x={452} y={124}>
              {edges.revise}
            </Note>
            <Note x={552} y={192} anchor="end">
              {edges.patch}
            </Note>
            <Note x={452} y={276}>
              {edges.pass}
            </Note>
            <Note x={212} y={180}>
              {edges.reply}
            </Note>
          </>
        )}
        {nodes.map((node, i) => (
          <Stage
            key={node.name}
            node={node}
            at={(compact ? narrowFlow : wideStations)[i]}
            w={compact ? 216 : i === 2 ? 160 : 176}
            h={compact ? 80 : 88}
            step={i}
            state={state(i)}
            kind={
              i === 0 || i === 5 ? "boundary" : i === 3 ? "outcome" : "process"
            }
          />
        ))}
      </Drawing>
    );
  });
}

export function BeforeAfterForm({
  diagram,
  k,
  playing,
}: Playback<BeforeAfterDiagram>) {
  const { before, after } = diagram;
  return [false, true].map((compact) => {
    const id = "hosted-mcp";
    const endX = compact ? 144 : 404,
      agentW = compact ? 96 : 176,
      endW = compact ? 172 : 256;
    const link = (i: number, d: string) => (
      <Link
        {...{ id, compact, playing, d }}
        state={nodeState(i, k, 3)}
        before={i === 0}
      />
    );
    return (
      <Drawing key={id + compact} {...{ id, diagram, compact }} height={340}>
        <path
          className="hm-divider"
          d={compact ? "M4 132 H316" : "M4 132 H660"}
        />
        <g className="hm-comparison" data-before="" data-selected={k === 0}>
          <Note x={4} y={16} anchor="start">
            {before.label}
          </Note>
          {link(0, compact ? "M100 76 H140" : "M180 76 H400")}
          <Note x={compact ? 230 : 292} y={compact ? 16 : 64}>
            {before.edge}
          </Note>
          <Stage
            node={before.agent}
            state="lit"
            at={[4, 40]}
            w={agentW}
            h={72}
            kind="boundary"
          />
          <Stage
            node={before.server}
            state={k === 0 ? "act" : "lit"}
            at={[endX, 40]}
            w={endW}
            h={72}
            kind="before"
          />
        </g>
        <g className="hm-comparison" data-selected={k !== 0}>
          <Note x={4} y={160} anchor="start">
            {after.label}
          </Note>
          {link(
            1,
            compact
              ? "M100 240 H112 Q120 240 120 232 V212 Q120 204 128 204 H140"
              : "M180 240 H284 Q292 240 292 232 V212 Q292 204 300 204 H400",
          )}
          {link(
            2,
            compact
              ? "M100 264 H112 Q120 264 120 272 V292 Q120 300 128 300 H140"
              : "M180 264 H284 Q292 264 292 272 V292 Q292 300 300 300 H400",
          )}
          <Stage
            node={after.agent}
            at={[4, 216]}
            w={agentW}
            h={72}
            state="lit"
            kind="boundary"
          />
          {[after.account, after.keyless].map((node, i) => (
            <Stage
              key={node.name}
              node={node}
              at={[endX, 168 + 96 * i]}
              w={endW}
              h={72}
              state={nodeState(i + 1, k, 3)}
            />
          ))}
        </g>
      </Drawing>
    );
  });
}

export function LoopForm({ diagram, k, playing }: Playback<LoopDiagram>) {
  const { stations } = diagram;
  return [false, true].map((compact) => {
    const id = "ax-retest";
    const state = (i: number) => nodeState(i, k, stations.length);
    const link = (
      i: number,
      wide: string,
      narrow: string,
      feedback = false,
    ) => (
      <Link
        {...{ id, compact, playing, feedback }}
        state={state(i)}
        d={compact ? narrow : wide}
      />
    );
    return (
      <Drawing
        key={id + compact}
        {...{ id, compact, diagram }}
        height={compact ? 444 : 356}
      >
        <Note x={compact ? 76 : 92} y={16}>
          {diagram.entry}
        </Note>
        {link(0, "M92 24 V40", "M76 24 V40")}
        {link(1, "M180 80 H240", "M148 80 H168")}
        {link(2, "M420 80 H480", "M244 116 V160")}
        {link(3, "M572 116 V196", "M244 236 V280")}
        {link(4, "M484 236 H424", "M172 320 H152")}
        {link(5, "M244 236 H184", "M76 284 V240")}
        {link(0, "M92 200 V120", "M76 164 V120", true)}
        <Note x={compact ? 88 : 104} y={compact ? 144 : 164} anchor="start">
          {diagram.retest}
        </Note>
        {link(4, "M332 308 V276", "M76 396 V360")}
        {stations.map((node, i) => (
          <Stage
            key={node.name}
            node={node}
            at={(compact ? narrowLoop : wideLoop)[i]}
            w={compact ? 144 : 176}
            h={72}
            state={state(i)}
            step={i}
            kind={i === 5 ? "outcome" : "process"}
          />
        ))}
        <Stage
          node={diagram.side}
          at={compact ? [4, 396] : [204, 308]}
          w={compact ? 312 : 256}
          h={44}
          state={k >= 4 ? "lit" : "next"}
          kind="input"
        />
      </Drawing>
    );
  });
}
