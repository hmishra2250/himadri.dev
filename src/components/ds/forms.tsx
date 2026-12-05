import type { CSSProperties, ReactNode } from "react";
import type {
  BeforeAfterDiagram,
  CodingAgentDiagram,
  DiagramNode,
  LoopDiagram,
} from "@/content/site";

/**
 * The three diagram forms from board 05: flow, loop, and before and after.
 * Each draws one step `k` of `n` (k === n is the rest state, every step lit).
 * Inline styles here are grid geometry only; colours and states are classes.
 */

export type StepState = "lit" | "act" | "next";

export const nodeState = (i: number, k: number, n: number): StepState =>
  k >= n || i < k ? "lit" : i === k ? "act" : "next";

export const edgeState = (j: number, k: number, n: number): StepState =>
  k < n && j === k ? "act" : k >= n || j < k ? "lit" : "next";

type Dir = "r" | "l" | "d" | "u";

function Node({
  node,
  state,
  style,
  index,
  className = "",
}: {
  node: DiagramNode;
  state: StepState;
  style?: CSSProperties;
  index?: number;
  className?: string;
}) {
  return (
    <div className={`hm-nd ${className}`} data-state={state} style={style}>
      <b>{node.name}</b>
      {index !== undefined ? <small>{index}</small> : null}
      {node.sub?.map((line) => (
        <small key={line}>{line}</small>
      ))}
    </div>
  );
}

function Edge({
  dir,
  state,
  playing,
  style,
  children,
  className = "",
}: {
  dir: Dir;
  state: StepState;
  playing: boolean;
  style?: CSSProperties;
  children?: ReactNode;
  className?: string;
}) {
  const horizontal = dir === "r" || dir === "l";
  const line = <span className="hm-ln" />;
  const head = <span className={`hm-hd hm-hd--${dir}`} />;
  return (
    <div
      className={`hm-edge ${className}`}
      data-state={state}
      data-dir={dir}
      data-flow={playing && state === "act" ? "" : undefined}
      style={style}
    >
      <div className={horizontal ? "hm-eh" : "hm-ev"}>
        {dir === "r" || dir === "d" ? (
          <>
            {line}
            {head}
          </>
        ) : (
          <>
            {head}
            {line}
          </>
        )}
      </div>
      {children}
    </div>
  );
}

/** Split "Reply · same PR" so the part after the dot hides at compact width */
function Label({ text, style }: { text: string; style?: CSSProperties }) {
  const [first, ...rest] = text.split(" · ");
  return (
    <span className="hm-ml" style={style}>
      {first}
      {rest.length ? (
        <span className="hm-wide"> · {rest.join(" · ")}</span>
      ) : null}
    </span>
  );
}

const at = (column: number | string, row: number | string): CSSProperties => ({
  gridColumn: column,
  gridRow: row,
});
const middle: CSSProperties = { alignSelf: "center" };
const vertical: CSSProperties = {
  position: "relative",
  display: "flex",
  justifyContent: "center",
};

const STATIONS: [number, number][] = [
  [1, 2],
  [3, 2],
  [5, 2],
  [5, 4],
  [3, 4],
  [1, 4],
];

/** Form 1, flow: the coding agent. A U-shaped path and a reply back into the sandbox. */
export function FlowForm({
  diagram,
  k,
  playing,
}: {
  diagram: CodingAgentDiagram;
  k: number;
  playing: boolean;
}) {
  const n = diagram.nodes.length;
  const e = (j: number) => edgeState(j, k, n);
  const half = "calc((100% - var(--g)) * .25";
  return (
    <div className="hm-flow">
      <div className="hm-zone" aria-hidden="true" />
      <span
        className="hm-ml"
        style={{ ...at("3 / 6", 1), ...middle, paddingLeft: 4 }}
      >
        {diagram.zone}
      </span>
      {diagram.nodes.map((node, i) => (
        <Node
          key={node.name}
          node={node}
          state={nodeState(i, k, n)}
          style={at(STATIONS[i][0], STATIONS[i][1])}
        />
      ))}
      <Edge
        dir="r"
        state={e(1)}
        playing={playing}
        style={{ ...at(2, 2), ...middle }}
      />
      <div
        style={{
          ...at(4, 2),
          ...middle,
          display: "flex",
          flexDirection: "column",
          gap: 8,
        }}
      >
        <Edge dir="r" state={e(2)} playing={playing} />
        <Edge dir="l" state={e(2)} playing={playing}>
          <span className="hm-ml hm-wide hm-edge-note">
            {diagram.edges.revise}
          </span>
        </Edge>
      </div>
      <Edge
        dir="d"
        state={e(3)}
        playing={playing}
        style={{ ...at(5, 3), ...vertical }}
      >
        <Label
          text={diagram.edges.patch}
          style={{
            position: "absolute",
            right: "calc(50% + 12px)",
            top: "50%",
            transform: "translateY(-50%)",
          }}
        />
      </Edge>
      <Edge
        dir="l"
        state={e(4)}
        playing={playing}
        style={{ ...at(4, 4), ...middle, position: "relative" }}
      >
        <span
          className="hm-ml hm-wide"
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            bottom: 16,
            textAlign: "center",
          }}
        >
          {diagram.edges.pass}
        </span>
      </Edge>
      <Edge
        dir="l"
        state={e(5)}
        playing={playing}
        style={{ ...at(2, 4), ...middle }}
      />
      <div
        className="hm-edge"
        data-state={e(5)}
        aria-hidden="true"
        style={{ ...at("1 / 4", 3), position: "relative" }}
      >
        <span
          className="hm-reply-line"
          style={{
            left: `${half} - 1px)`,
            width: "calc((100% - var(--g)) * .5 + var(--g) + 2px)",
            top: "50%",
            bottom: 0,
            borderLeft: "2px solid",
            borderTop: "2px solid",
            borderColor: "var(--e)",
          }}
        />
        <span
          className="hm-reply-line"
          style={{
            left: "calc((100% - var(--g)) * .75 + var(--g) - 1px)",
            top: 6,
            height: "calc(50% - 4px)",
            borderLeft: "2px solid var(--e)",
          }}
        />
        <span
          className="hm-hd hm-hd--u"
          style={{
            position: "absolute",
            left: "calc((100% - var(--g)) * .75 + var(--g) - 5px)",
            top: 0,
          }}
        />
        <Label
          text={diagram.edges.reply}
          style={{
            position: "absolute",
            left: `${half} + 12px)`,
            bottom: "calc(50% + 6px)",
          }}
        />
      </div>
    </div>
  );
}

/** Form 3, loop: the harness. Six stations clockwise, an entry, a re-test and a side input. */
export function LoopForm({
  diagram,
  k,
  playing,
}: {
  diagram: LoopDiagram;
  k: number;
  playing: boolean;
}) {
  const n = diagram.stations.length;
  const e = (j: number) => edgeState(j, k, n);
  return (
    <div className="hm-loop">
      <span
        className="hm-ml"
        data-state={k === 0 ? "act" : undefined}
        style={{ ...at("1 / 4", 1), ...middle }}
      >
        {diagram.entry} ↓
      </span>
      {diagram.stations.map((node, i) => (
        <Node
          key={node.name}
          node={node}
          index={i + 1}
          state={nodeState(i, k, n)}
          style={at(STATIONS[i][0], STATIONS[i][1])}
        />
      ))}
      <Edge
        dir="r"
        state={e(1)}
        playing={playing}
        style={{ ...at(2, 2), ...middle }}
      />
      <Edge
        dir="r"
        state={e(2)}
        playing={playing}
        style={{ ...at(4, 2), ...middle }}
      />
      <Edge
        dir="d"
        state={e(3)}
        playing={playing}
        style={{ ...at(5, 3), ...vertical }}
      />
      <Edge
        dir="l"
        state={e(4)}
        playing={playing}
        style={{ ...at(4, 4), ...middle }}
      />
      <Edge
        dir="l"
        state={e(5)}
        playing={playing}
        style={{ ...at(2, 4), ...middle }}
      />
      <Edge
        dir="u"
        state={e(0)}
        playing={playing}
        style={{ ...at(1, 3), ...vertical }}
      >
        <span
          className="hm-ml"
          style={{
            position: "absolute",
            left: "calc(50% + 12px)",
            top: "50%",
            transform: "translateY(-50%)",
          }}
        >
          {diagram.retest}
        </span>
      </Edge>
      <Edge
        dir="u"
        state={e(4)}
        playing={playing}
        style={{ ...at(3, 5), ...vertical }}
      />
      <Node
        node={diagram.side}
        state={k >= 4 ? "lit" : "next"}
        className="hm-nd--side"
        style={at(3, 6)}
      />
    </div>
  );
}

/** Form 2, before and after: the hosted MCP server. Both rows always show; emphasis moves. */
export function BeforeAfterForm({
  diagram,
  k,
  playing,
}: {
  diagram: BeforeAfterDiagram;
  k: number;
  playing: boolean;
}) {
  const n = diagram.stepNames.length;
  const { before, after } = diagram;
  const endpoint = (i: number): StepState =>
    k === i ? "act" : k > i ? "lit" : "next";
  return (
    <div className="hm-ba">
      <div className="hm-ba-row" data-dim={k === 0 ? undefined : ""}>
        <span className="hm-ml hm-ba-key">{before.label}</span>
        <div className="hm-ba-line">
          <Node node={before.agent} state="lit" style={{ flex: "0 0 28%" }} />
          <div style={{ flex: 1, position: "relative", padding: "0 4px" }}>
            <div className="hm-edge hm-edge--before">
              <div className="hm-eh">
                <span className="hm-ln" />
                <span className="hm-hd hm-hd--r" />
              </div>
            </div>
            <span
              className="hm-ml hm-ba-key hm-wide"
              style={{
                position: "absolute",
                left: 0,
                right: 0,
                bottom: 16,
                textAlign: "center",
              }}
            >
              {before.edge}
            </span>
          </div>
          <div
            className="hm-nd hm-nd--before"
            data-state="lit"
            data-ring={k === 0 ? "" : undefined}
            style={{ flex: "0 0 42%" }}
          >
            <b>{before.server.name}</b>
            {before.server.sub?.map((line) => (
              <small key={line} className="hm-keep">
                ✕ {line}
              </small>
            ))}
          </div>
        </div>
      </div>
      <div className="hm-ba-row" data-dim={k === 0 ? "" : undefined}>
        <span className="hm-ml hm-ba-key hm-ba-key--after">{after.label}</span>
        <div className="hm-ba-line">
          <Node node={after.agent} state="lit" style={{ flex: "0 0 28%" }} />
          <div
            style={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              gap: 12,
              paddingLeft: 4,
            }}
          >
            {[after.account, after.keyless].map((node, i) => (
              <div key={node.name} className="hm-ba-line">
                <Edge
                  dir="r"
                  state={edgeState(i + 1, k, n)}
                  playing={playing}
                  style={{ flex: 1, paddingRight: 4 }}
                />
                <Node
                  node={node}
                  state={endpoint(i + 1)}
                  style={{ flex: "0 0 64%" }}
                />
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
