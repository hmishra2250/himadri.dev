// Static checks for the generated boards: holes resolve, handlers run, tags balance, content rules hold.
import { readFileSync, readdirSync } from "node:fs";

const dir = process.argv[2];
const files = readdirSync(dir).filter((f) => f.endsWith(".dc.html"));
let failed = 0;
const fail = (f, m) => { failed++; console.log(`FAIL ${f}: ${m}`); };

const VOID = new Set(["meta", "link", "img", "br", "hr", "input", "source", "path", "line"]);

for (const f of files) {
  const html = readFileSync(`${dir}/${f}`, "utf8");
  const style = html.split("<style>")[1].split("</style>")[0].trim().split("\n");
  if (style.length > 25) fail(f, `helmet has ${style.length} style lines`);
  if (!html.includes('<script src="./support.js"></script>')) fail(f, "support.js line missing");
  const body = html.split("</helmet>")[1].split("</x-dc>")[0];
  const props = JSON.parse(html.match(/data-props='([^']*)'/)[1]);
  const script = html.split("data-dc-script")[1].split(">").slice(1).join(">").split("</script>")[0];

  // ---- content rules
  const text = body.replace(/<[^>]+>/g, " ");
  if (/—/.test(html)) fail(f, "em dash");
  const contr = text.match(/\b\w+(?:n't|'re|'ve|'ll|'m|'d)\b|\b(?:it|that|there|here|what|he|she|let)'s\b/gi);
  if (contr) fail(f, `contractions: ${contr.join(", ")}`);
  for (const [re, why] of [
    [/mudita-forge|zoe-ui-design|agent-experience-lab|firebrain/i, "private repo"],
    [/\/Users\/|\/home\/|scratchpad|\/private\/tmp/i, "local path"],
    [/[\w.+-]+@[\w-]+\.[a-z]{2,}|mailto:/i, "email address"],
    [/\b(?:Forge|Zoe|StrikeArc|PID agent)\b/, "Mudita product name"],
    [/48\s*[-–]\s*72\s*h|\b10x\b|93%\s*(?:to|→)\s*98%/i, "retired metric"],
    [/open to|hire me/i, "job signal"],
    [/backdrop-filter|blur\(/i, "blur"],
    [/stroke-dashoffset|@keyframes hm/i, "old motion"],
    [/\(Contract\)/, "contract label"],
    [/#B8C5CC|#5F717B|#9B6A11|#C9D6FF|#22323B/i, "retired colour"],
    [/font-size:(?:9|10|13|16|18|19|22|26|28|36|64|88|96)px/, "off-scale font size"],
    [/border-radius:(?:10|14|16|20)px/, "off-scale radius"],
  ]) if (re.test(html)) fail(f, `${why}: ${html.match(re)[0]}`);

  // ---- tag balance
  const stack = [];
  for (const m of body.matchAll(/<\/?([a-zA-Z][\w-]*)[^>]*?(\/?)>/g)) {
    const [tag, name] = [m[0], m[1].toLowerCase()];
    if (VOID.has(name) || m[2] === "/") continue;
    if (tag.startsWith("</")) {
      const top = stack.pop();
      if (top !== name) { fail(f, `tag mismatch: </${name}> closes <${top}>`); break; }
    } else stack.push(name);
  }
  if (stack.length) fail(f, `unclosed: ${stack.join(",")}`);

  // ---- holes resolve against renderVals
  class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } setState(o) { Object.assign(this.state, typeof o === "function" ? o(this.state) : o); } }
  let C;
  try { C = new Function("DCLogic", "document", script + "\nreturn Component;")(DCLogic, { hidden: false, getElementById: () => null }); }
  catch (e) { fail(f, `script does not parse: ${e.message}`); continue; }
  const defaults = Object.fromEntries(Object.entries(props).filter(([k]) => k !== "$preview").map(([k, v]) => [k, v.default]));
  const inst = new C(defaults);
  const timers = [];
  const realSI = globalThis.setInterval;
  globalThis.setInterval = (fn, ms) => { const t = realSI(() => {}, 1e9); timers.push([t, fn]); return t; };
  const run = (label) => {
    try { return inst.renderVals(); } catch (e) { fail(f, `renderVals throws after ${label}: ${e.message}`); return null; }
  };
  let vals = run("construct");
  if (!vals) { globalThis.setInterval = realSI; continue; }
  if (defaults.showSpecs !== undefined && vals.specs !== false) fail(f, "showSpecs does not default to false");

  const get = (o, p) => p.split(".").reduce((a, k) => (a == null ? undefined : a[k]), o);
  const scope = [];
  const tokens = body.split(/(<sc-for[^>]*>|<\/sc-for>)/);
  for (const tk of tokens) {
    if (tk.startsWith("<sc-for")) {
      const list = tk.match(/list="\{\{ ([\w.]+) \}\}"/)[1];
      const as = tk.match(/as="(\w+)"/)[1];
      const arr = scope.length && list.startsWith(scope.at(-1).as + ".") ? get(scope.at(-1).item, list.slice(scope.at(-1).as.length + 1)) : get(vals, list);
      if (!Array.isArray(arr) || !arr.length) fail(f, `sc-for list ${list} is not a non-empty array`);
      scope.push({ as, item: Array.isArray(arr) ? arr[0] : undefined });
      continue;
    }
    if (tk === "</sc-for>") { scope.pop(); continue; }
    for (const m of tk.matchAll(/\{\{ ([\w.]+) \}\}/g)) {
      const p = m[1];
      if (p === "true" || p === "false") continue;
      const sc = [...scope].reverse().find((s) => p === s.as || p.startsWith(s.as + "."));
      const v = sc ? (p === sc.as ? sc.item : get(sc.item, p.slice(sc.as.length + 1))) : get(vals, p);
      if (v === undefined) fail(f, `hole ${p} is undefined`);
    }
  }

  // ---- exercise every handler once, then re-render
  const handlers = [];
  const walk = (o, path, depth) => {
    if (depth > 4 || o == null) return;
    if (typeof o === "function") { handlers.push([path, o]); return; }
    if (Array.isArray(o)) { if (o.length) walk(o[0], path + ".0", depth + 1); return; }
    if (typeof o === "object") for (const [k, v] of Object.entries(o)) walk(v, path ? path + "." + k : k, depth + 1);
  };
  walk(vals, "", 0);
  for (const [p, h] of handlers) {
    try { h(); } catch (e) { fail(f, `handler ${p} throws: ${e.message}`); }
    vals = run(p) || vals;
    // fire any timers a handler started, several times
    for (let i = 0; i < 8; i++) for (const [, fn] of timers.slice()) { try { fn(); } catch (e) { fail(f, `timer after ${p} throws: ${e.message}`); } }
    vals = run(p + " timers") || vals;
  }
  timers.forEach(([t]) => clearInterval(t));
  globalThis.setInterval = realSI;
  console.log(`ok   ${f}: ${style.length} css lines, ${handlers.length} handlers`);
}
process.exit(failed ? 1 : 0);
