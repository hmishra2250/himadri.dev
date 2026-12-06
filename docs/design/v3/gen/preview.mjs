// Static preview of a board outside the canvas: holes filled from its own renderVals,
// spec notes shown, so a headless browser can measure and screenshot it.
// Usage: node gen/preview.mjs <board.dc.html> <out.html>
import { readFileSync, writeFileSync } from "node:fs";

const [src, out] = process.argv.slice(2);
const html = readFileSync(src, "utf8");
const head = html.split("<helmet>")[1].split("</helmet>")[0];
let body = html.split("</helmet>")[1].split("</x-dc>")[0];
const script = html.split("data-dc-script")[1].split(">").slice(1).join(">").split("</script>")[0];
class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } setState(o) { Object.assign(this.state, o); } }
const C = new Function("DCLogic", "document", script + "\nreturn Component;")(DCLogic, { hidden: false, getElementById: () => null });
const vals = new C({ showSpecs: false }).renderVals();
const get = (p) => p.split(".").reduce((a, k) => (a == null ? undefined : a[k]), vals);
body = body
  .replace(/<sc-if value="\{\{ specs \}\}"[^>]*>.*?<\/sc-if>/gs, "")
  .replace(/<\/?sc-if[^>]*>/g, "")
  .replace(/\{\{ ([\w.]+) \}\}/g, (_, p) => (p === "true" || p === "false" ? p : String(get(p) ?? "")));
writeFileSync(
  out,
  `<!doctype html><html><head><meta charset="utf-8">${head.replaceAll('src="/_blob/', 'src="https://claude.ai/_blob/')}</head>` +
    `<body><div id="root" style="width:1440px">${body}</div>` +
    `<script>document.fonts.ready.then(()=>setTimeout(()=>{document.title='H='+Math.ceil(document.getElementById('root').getBoundingClientRect().height);` +
    `const over=[...document.querySelectorAll('section')].filter(s=>s.style.height&&s.scrollHeight>s.clientHeight+1).map(s=>s.scrollHeight+'>'+s.clientHeight);document.title+=' OVER='+over.join(',')},300))</script></body></html>`,
);
