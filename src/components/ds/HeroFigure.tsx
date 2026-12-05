"use client";

import {
  useCallback,
  useEffect,
  useReducer,
  useRef,
  type CSSProperties,
  type ReactNode,
} from "react";
import type {
  BeforeAfterDiagram,
  CodingAgentDiagram,
  IndexItem,
  LoopDiagram,
} from "@/content/site";
import { BeforeAfterForm, FlowForm, LoopForm, nodeState } from "./forms";
import { useDocumentHidden, useReducedMotion, useVisibility } from "./hooks";
import { Status } from "./primitives";

/**
 * FIG. 0 and the three work cards (C12). The only autoplay on the site: it
 * loops one system at 3 seconds a step and pauses on hover, on focus, when
 * under half in view, in a hidden tab, with its own button, and under reduced
 * motion (where it starts paused and the button plays it). Hovering or
 * focusing a card selects that system.
 */

type State = {
  system: number;
  k: number;
  hover: boolean;
  focus: boolean;
  visible: boolean;
  /** The visitor's own choice; null follows the reduced-motion setting */
  choice: "play" | "pause" | null;
};
type Action =
  | { type: "tick"; n: number }
  | { type: "select"; system: number; n: number }
  | { type: "hover" | "focus" | "visible"; value: boolean }
  | { type: "choose"; choice: "play" | "pause" };

function reducer(state: State, action: Action): State {
  switch (action.type) {
    case "tick":
      return { ...state, k: state.k >= action.n ? 0 : state.k + 1 };
    case "select":
      return state.system === action.system
        ? state
        : { ...state, system: action.system, k: action.n };
    case "hover":
    case "focus":
    case "visible":
      return { ...state, [action.type]: action.value };
    case "choose":
      return { ...state, choice: action.choice };
  }
}

export function HeroFigure({
  index,
  forms,
  words,
  children,
}: {
  /** The hero text, rendered on the server, in the left column */
  children: ReactNode;
  index: readonly IndexItem[];
  forms: {
    flow: CodingAgentDiagram;
    ba: BeforeAfterDiagram;
    loop: LoopDiagram;
  };
  words: {
    pause: string;
    play: string;
    cards: string;
  };
}) {
  const lengths = index.map((item) => item.teaser.length);
  const [state, dispatch] = useReducer(reducer, {
    system: 0,
    k: lengths[0],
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
  const n = lengths[state.system];
  const { system, k } = state;

  const onView = useCallback(
    (_: number, visible: boolean) =>
      dispatch({ type: "visible", value: visible }),
    [],
  );
  useVisibility(ref, 0.5, onView);

  useEffect(() => {
    if (!on) return;
    const timer = setInterval(() => dispatch({ type: "tick", n }), 3000);
    return () => clearInterval(timer);
  }, [on, n]);

  const item = index[system];
  const caption = k >= n ? item.line : item.teaser[k];
  const desc = [forms.flow.desc, forms.ba.desc, forms.loop.desc][system];
  const select = (i: number) =>
    dispatch({ type: "select", system: i, n: lengths[i] });
  const mouse = (event: { pointerType: string }) =>
    event.pointerType === "mouse";

  return (
    <>
      <div className="hm-hero-grid">
        {children}
        <div
          ref={ref}
          className="hm-panel hm-panel--hero hm-ink"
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
            <span>{item.figure}</span>
            <span className="hm-panel-tools">
              <span
                className="hm-live"
                data-on={on ? "" : undefined}
                aria-hidden="true"
              >
                <span className="hm-live-dot" />
              </span>
              <button
                type="button"
                className="hm-ctl"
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
          <div className="hm-fig hm-fig--hero" role="img" aria-label={desc}>
            {system === 0 ? (
              <FlowForm diagram={forms.flow} k={k} playing={on} />
            ) : system === 1 ? (
              <BeforeAfterForm diagram={forms.ba} k={k} playing={on} />
            ) : (
              <LoopForm diagram={forms.loop} k={k} playing={on} />
            )}
          </div>
          <div className="hm-bars" aria-hidden="true">
            {item.teaser.map((step, i) => (
              <span key={step} data-state={nodeState(i, k, n)} />
            ))}
          </div>
          <p className="hm-caption hm-caption--hero">{caption}</p>
        </div>
      </div>
      <nav className="hm-cards" aria-label={words.cards}>
        {index.map((card, i) => {
          const selected = i === system;
          const progress = selected
            ? (Math.min(k, lengths[i]) + 1) / (lengths[i] + 1)
            : 0;
          return (
            <a
              key={card.href}
              href={card.href}
              className="hm-card hm-lift hm-rise"
              data-selected={selected ? "" : undefined}
              style={{ "--i": i } as CSSProperties}
              onPointerEnter={(event) => mouse(event) && select(i)}
              onFocus={() => select(i)}
            >
              <span
                className="hm-card-bar"
                aria-hidden="true"
                data-run={selected && on && k > 0 ? "" : undefined}
                style={{ "--p": progress } as CSSProperties}
              />
              <span className="hm-card-top hm-label">
                <span>{card.label}</span>
                <Status status={card.status} />
              </span>
              <span className="hm-title">{card.title}</span>
              <span className="hm-card-line">
                {card.line}{" "}
                <span className="hm-arw" aria-hidden="true">
                  →
                </span>
              </span>
            </a>
          );
        })}
      </nav>
    </>
  );
}
