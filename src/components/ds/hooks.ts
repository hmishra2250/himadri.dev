"use client";

import {
  useEffect,
  useState,
  useSyncExternalStore,
  type RefObject,
} from "react";

const REDUCE = "(prefers-reduced-motion: reduce)";

function subscribeReduced(callback: () => void) {
  const query = window.matchMedia(REDUCE);
  query.addEventListener("change", callback);
  return () => query.removeEventListener("change", callback);
}

/** True when the visitor asks for less motion. False on the server. */
export function useReducedMotion() {
  return useSyncExternalStore(
    subscribeReduced,
    () => window.matchMedia(REDUCE).matches,
    () => false,
  );
}

function subscribeVisibility(callback: () => void) {
  document.addEventListener("visibilitychange", callback);
  return () => document.removeEventListener("visibilitychange", callback);
}

/** True while the tab is hidden. False on the server. */
export function useDocumentHidden() {
  return useSyncExternalStore(
    subscribeVisibility,
    () => document.hidden,
    () => false,
  );
}

/**
 * Calls `onChange` with the share of `ref` in view, at `threshold`.
 * Does nothing where IntersectionObserver is missing.
 */
export function useVisibility(
  ref: RefObject<HTMLElement | null>,
  threshold: number,
  onChange: (ratio: number, visible: boolean) => void,
) {
  useEffect(() => {
    const element = ref.current;
    if (!element || typeof IntersectionObserver === "undefined") return;
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          onChange(
            entry.intersectionRatio,
            entry.isIntersecting && entry.intersectionRatio >= threshold,
          );
        }
      },
      { threshold: [0, threshold, 1] },
    );
    observer.observe(element);
    return () => observer.disconnect();
  }, [ref, threshold, onChange]);
}

/**
 * Grow-once for charts: "static" until we know the chart starts out of view,
 * then "armed" (bars at zero, no transition), then "shown" (bars grow once).
 * Without JavaScript, or under reduced motion, the bars simply show.
 */
export function useGrowOnce(ref: RefObject<HTMLElement | null>) {
  const [phase, setPhase] = useState<"static" | "armed" | "shown">("static");
  const reduced = useReducedMotion();
  useEffect(() => {
    const element = ref.current;
    if (reduced || !element || typeof IntersectionObserver === "undefined") {
      return;
    }
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting && entry.intersectionRatio >= 0.3) {
            setPhase((current) => (current === "armed" ? "shown" : current));
            observer.disconnect();
          } else if (!entry.isIntersecting) {
            setPhase((current) => (current === "static" ? "armed" : current));
          }
        }
      },
      { threshold: [0, 0.3] },
    );
    observer.observe(element);
    return () => observer.disconnect();
  }, [ref, reduced]);
  return phase;
}
