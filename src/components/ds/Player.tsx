"use client";

import { useCallback, useEffect, useReducer, useRef } from "react";
import {
  player as words,
  type BeforeAfterDiagram,
  type BeforeAfterMetric,
  type CodingAgentDiagram,
  type LoopDiagram,
} from "@/content/site";
import { BeforeAfterChart } from "./Charts";
import { BeforeAfterForm, FlowForm, LoopForm, nodeState } from "./forms";
import { useReducedMotion, useVisibility } from "./hooks";

/**
 * FIG. 1 to 3: a figure that rests with every step lit, plays once when 60%
 * of it is in view (never under reduced motion), and returns to rest. Play,
 * previous, next and the step bars stay available throughout.
 */

type State = { k: number; playing: boolean; started: boolean };
type Action =
  | { type: "tick"; n: number }
  | { type: "play"; n: number }
  | { type: "pause" }
  | { type: "go"; k: number }
  | { type: "auto" };

function reducer(state: State, action: Action): State {
  switch (action.type) {
    case "tick":
      if (!state.playing) return state;
      return state.k >= action.n - 1
        ? { ...state, k: action.n, playing: false }
        : { ...state, k: state.k + 1 };
    case "play":
      return {
        k: state.k >= action.n ? 0 : state.k,
        playing: true,
        started: true,
      };
    case "pause":
      return { ...state, playing: false };
    case "go":
      return { k: action.k, playing: false, started: true };
    case "auto":
      return state.started ? state : { k: 0, playing: true, started: true };
  }
}

type Figure =
  | { kind: "flow"; diagram: CodingAgentDiagram }
  | { kind: "loop"; diagram: LoopDiagram }
  | {
      kind: "ba";
      diagram: BeforeAfterDiagram;
      chart: {
        label: string;
        keys: { before: string; after: string };
        metrics: BeforeAfterMetric[];
      };
    };

const stepNames = (figure: Figure): string[] =>
  figure.kind === "flow"
    ? figure.diagram.nodes.map((node) => node.name)
    : figure.kind === "loop"
      ? figure.diagram.stations.map((node) => node.name)
      : figure.diagram.stepNames;

export function FigurePlayer(props: Figure) {
  const { diagram } = props;
  const names = stepNames(props);
  const n = names.length;
  const [state, dispatch] = useReducer(reducer, {
    k: n,
    playing: false,
    started: false,
  });
  const { k, playing } = state;
  const reduced = useReducedMotion();
  const ref = useRef<HTMLDivElement>(null);

  const onView = useCallback(
    (_: number, visible: boolean) => {
      if (visible && !reduced) dispatch({ type: "auto" });
    },
    [reduced],
  );
  useVisibility(ref, 0.6, onView);

  useEffect(() => {
    if (!playing) return;
    const timer = setInterval(() => {
      if (!document.hidden) dispatch({ type: "tick", n });
    }, 3000);
    return () => clearInterval(timer);
  }, [playing, n]);

  const atRest = k >= n;
  const caption = atRest ? diagram.rest : diagram.steps[k];
  const status = playing ? words.playing : words.paused;

  const panel = (
    <div className="hm-panel hm-ink">
      <div className="hm-panel-head hm-label">
        <span>{diagram.label}</span>
        {props.kind === "ba" ? (
          <div
            className="hm-toggle"
            role="radiogroup"
            aria-label={props.diagram.toggle.label}
            data-after={k === 0 ? undefined : ""}
          >
            <span className="hm-toggle-thumb" aria-hidden="true" />
            <button
              type="button"
              role="radio"
              aria-checked={k === 0}
              onClick={() => dispatch({ type: "go", k: 0 })}
            >
              {props.diagram.toggle.before}
            </button>
            <button
              type="button"
              role="radio"
              aria-checked={k !== 0}
              onClick={() => dispatch({ type: "go", k: n })}
            >
              {props.diagram.toggle.after}
            </button>
          </div>
        ) : atRest ? null : (
          <span className="hm-live" data-on={playing ? "" : undefined}>
            <span className="hm-live-dot" aria-hidden="true" />
            {status}
          </span>
        )}
      </div>
      <div ref={ref} className="hm-fig" role="img" aria-label={diagram.desc}>
        {props.kind === "flow" ? (
          <FlowForm diagram={props.diagram} k={k} playing={playing} />
        ) : props.kind === "loop" ? (
          <LoopForm diagram={props.diagram} k={k} playing={playing} />
        ) : (
          <BeforeAfterForm diagram={props.diagram} k={k} playing={playing} />
        )}
      </div>
      <div className="hm-player">
        <div className="hm-player-buttons">
          <button
            type="button"
            className="hm-ctl hm-ctl--wide"
            onClick={() =>
              dispatch(playing ? { type: "pause" } : { type: "play", n })
            }
          >
            {playing ? words.pause : words.play}
          </button>
          <button
            type="button"
            className="hm-ctl hm-ctl--icon"
            aria-label={words.previous}
            onClick={() =>
              dispatch({ type: "go", k: atRest ? n - 1 : Math.max(0, k - 1) })
            }
          >
            ←
          </button>
          <button
            type="button"
            className="hm-ctl hm-ctl--icon"
            aria-label={words.next}
            onClick={() =>
              dispatch({ type: "go", k: atRest ? 0 : Math.min(n, k + 1) })
            }
          >
            →
          </button>
        </div>
        <div className="hm-steps">
          {names.map((name, i) => (
            <button
              key={name}
              type="button"
              className="hm-step"
              data-state={nodeState(i, k, n)}
              aria-label={`${words.step} ${i + 1} ${words.of} ${n}: ${name}`}
              aria-current={k === i ? "step" : undefined}
              onClick={() => dispatch({ type: "go", k: i })}
            >
              <span />
            </button>
          ))}
        </div>
      </div>
      <p className="hm-caption" aria-live={playing ? "off" : "polite"}>
        {atRest ? null : (
          <span className="hm-caption-step hm-micro">
            {`${words.step} ${k + 1} ${words.of} ${n}`}
          </span>
        )}
        {caption}
      </p>
    </div>
  );

  if (props.kind !== "ba") return panel;
  return (
    <>
      {panel}
      <BeforeAfterChart
        label={props.chart.label}
        keys={props.chart.keys}
        metrics={props.chart.metrics}
        emphasis={k === 0 ? "before" : "after"}
      />
    </>
  );
}
