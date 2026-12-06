"use client";

import {
  useCallback,
  useEffect,
  useReducer,
  useRef,
  type CSSProperties,
} from "react";
import type { MapNode, PathMapWords } from "@/content/site";
import type { StepState } from "./forms";
import { useDocumentHidden, useReducedMotion, useVisibility } from "./hooks";

/**
 * C17 and C12: FIG. 0, the path map, and its three marks. The only autoplay
 * on the site: it lights one system's mark for 3 seconds at a time, then
 * rests a beat with every part lit, and loops. It pauses on hover (mouse
 * only), on focus, when under half in view, in a hidden tab, with its own
 * button, and under reduced motion (where it starts paused and the button
 * plays it). Hovering or focusing a mark selects it. Grid areas are the map's
 * geometry; under 760px of figure width the CSS runs it top to bottom.
 */

/** k is the lit mark, 0 to 2; REST lights every part */
const REST = 3;

type Part = "person" | "agent" | "tools" | "product";
type Edge = "request" | "call" | "api";

/** What each mark lights: the agent, the tools, then the whole path */
const nodeStates: Record<number, Record<Part, StepState>> = {
  0: { person: "lit", agent: "act", tools: "next", product: "next" },
  1: { person: "lit", agent: "lit", tools: "act", product: "next" },
  2: { person: "lit", agent: "lit", tools: "lit", product: "lit" },
  3: { person: "lit", agent: "lit", tools: "lit", product: "lit" },
};
const edgeStates: Record<number, Record<Edge, StepState>> = {
  0: { request: "act", call: "next", api: "next" },
  1: { request: "lit", call: "act", api: "next" },
  2: { request: "act", call: "act", api: "act" },
  3: { request: "lit", call: "lit", api: "lit" },
};

type State = {
  k: number;
  hover: boolean;
  focus: boolean;
  visible: boolean;
  /** The visitor's own choice; null follows the reduced-motion setting */
  choice: "play" | "pause" | null;
};
type Action =
  | { type: "tick" }
  | { type: "select"; k: number }
  | { type: "hover" | "focus" | "visible"; value: boolean }
  | { type: "choose"; choice: "play" | "pause" };

function reducer(state: State, action: Action): State {
  switch (action.type) {
    case "tick":
      return { ...state, k: state.k >= REST ? 0 : state.k + 1 };
    case "select":
      return state.k === action.k ? state : { ...state, k: action.k };
    case "hover":
    case "focus":
    case "visible":
      return { ...state, [action.type]: action.value };
    case "choose":
      return { ...state, choice: action.choice };
  }
}

function Node({
  node,
  state,
  area,
}: {
  node: MapNode;
  state: StepState;
  area: Part;
}) {
  return (
    <div className="hm-nd" data-state={state} style={{ gridArea: area }}>
      <b>{node.name}</b>
      <small className="hm-keep">{node.sub}</small>
    </div>
  );
}

function MapEdge({
  label,
  state,
  playing,
  area,
}: {
  label: string;
  state: StepState;
  playing: boolean;
  area: string;
}) {
  return (
    <div
      className="hm-edge hm-map-edge"
      data-state={state}
      data-flow={playing && state === "act" ? "" : undefined}
      style={{ gridArea: area }}
    >
      <span className="hm-map-line">
        <span className="hm-ln" />
        <span className="hm-hd" />
      </span>
      <span className="hm-ml">{label}</span>
    </div>
  );
}

function Pin({ n, on, area }: { n: string; on: boolean; area?: string }) {
  return (
    <span
      className="hm-pin"
      data-on={on ? "" : undefined}
      style={area ? { gridArea: area } : undefined}
    >
      {n}
    </span>
  );
}

export function PathMap({ words }: { words: PathMapWords }) {
  const [state, dispatch] = useReducer(reducer, {
    k: REST,
    hover: false,
    focus: false,
    visible: true,
    choice: null,
  });
  const reduced = useReducedMotion();
  const hidden = useDocumentHidden();
  const ref = useRef<HTMLDivElement>(null);

  const wantsToPlay =
    state.choice === "play" || (state.choice === null && !reduced);
  const on =
    wantsToPlay && !state.hover && !state.focus && state.visible && !hidden;
  const { k } = state;

  const onView = useCallback(
    (_: number, visible: boolean) =>
      dispatch({ type: "visible", value: visible }),
    [],
  );
  useVisibility(ref, 0.5, onView);

  useEffect(() => {
    if (!on) return;
    const timer = setInterval(() => dispatch({ type: "tick" }), 3000);
    return () => clearInterval(timer);
  }, [on]);

  const nodes = nodeStates[k];
  const edges = edgeStates[k];
  const mouse = (event: { pointerType: string }) =>
    event.pointerType === "mouse";

  return (
    <div
      ref={ref}
      className="hm-panel hm-ink"
      onPointerEnter={(event) =>
        mouse(event) && dispatch({ type: "hover", value: true })
      }
      onPointerLeave={(event) =>
        mouse(event) && dispatch({ type: "hover", value: false })
      }
      onFocus={() => dispatch({ type: "focus", value: true })}
      onBlur={() => dispatch({ type: "focus", value: false })}
    >
      <div className="hm-panel-head hm-label">
        <span>{words.label}</span>
        <span className="hm-panel-tools">
          <span
            className="hm-live"
            data-on={on ? "" : undefined}
            aria-hidden="true"
          >
            <span className="hm-live-dot" />
            {on ? words.playing : words.paused}
          </span>
          <button
            type="button"
            className="hm-ctl hm-ctl--wide"
            onClick={() =>
              dispatch({
                type: "choose",
                choice: wantsToPlay ? "pause" : "play",
              })
            }
          >
            {wantsToPlay ? words.pause : words.play}
          </button>
        </span>
      </div>
      <div className="hm-fig" role="img" aria-label={words.desc}>
        <div className="hm-map">
          <span
            className="hm-map-zone"
            data-state={k === 2 ? "act" : "lit"}
            aria-hidden="true"
          />
          <Pin n={words.marks[0].pin} on={k === 0} area="pin1" />
          <Pin n={words.marks[1].pin} on={k === 1} area="pin2" />
          <Node node={words.nodes.person} state={nodes.person} area="person" />
          <MapEdge
            label={words.edges.request}
            state={edges.request}
            playing={on}
            area="e1"
          />
          <Node node={words.nodes.agent} state={nodes.agent} area="agent" />
          <MapEdge
            label={words.edges.call}
            state={edges.call}
            playing={on}
            area="e2"
          />
          <Node node={words.nodes.tools} state={nodes.tools} area="tools" />
          <MapEdge
            label={words.edges.api}
            state={edges.api}
            playing={on}
            area="e3"
          />
          <Node
            node={words.nodes.product}
            state={nodes.product}
            area="product"
          />
          <div className="hm-map-tests">
            <Pin n={words.marks[2].pin} on={k === 2} />
            <span className="hm-ml" data-state={k === 2 ? "act" : "lit"}>
              {words.tests}
            </span>
          </div>
        </div>
      </div>
      <nav className="hm-legend" aria-label={words.marksLabel}>
        {words.marks.map((mark, i) => {
          const selected = i === k;
          return (
            <a
              key={mark.href}
              href={mark.href}
              className="hm-legend-item hm-rise"
              data-selected={selected ? "" : undefined}
              style={{ "--i": i } as CSSProperties}
              onPointerEnter={(event) =>
                mouse(event) && dispatch({ type: "select", k: i })
              }
              onFocus={() => dispatch({ type: "select", k: i })}
            >
              <span
                className="hm-legend-bar"
                aria-hidden="true"
                data-run={selected && on ? "" : undefined}
              />
              <span className="hm-micro hm-legend-kick">{mark.label}</span>
              <span className="hm-legend-title">
                {mark.title}{" "}
                <span className="hm-legend-arrow" aria-hidden="true">
                  ↓
                </span>
              </span>
              <span className="hm-micro hm-legend-meta">{mark.meta}</span>
            </a>
          );
        })}
      </nav>
    </div>
  );
}
