import { readFileSync } from "node:fs";
const html = readFileSync(process.argv[2], "utf8");
const script = html.split("data-dc-script")[1].split(">").slice(1).join(">").split("</script>")[0];
class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } setState(o) { Object.assign(this.state, o); } }
const doc = { hidden: false, getElementById: () => null };
const C = new Function("DCLogic", "document", script + "\nreturn Component;")(DCLogic, doc);
const c = new C({ showSpecs: false });
const show = (t) => { const v = c.renderVals(); console.log(t.padEnd(22), "hs", c.state.hs, "hk", c.state.hk, "|", v.h.status, v.hBtn, "| card0", v.card0.s, v.card0.t, "| card1", v.card1.s, v.card1.t, "|", v.hCaption); };
show("start (rest)");
for (let i = 0; i < 8; i++) { c.heroTick(); show("tick " + (i + 1)); }
c.renderVals().hEnter(); c.heroTick(); show("hover + tick");
c.renderVals().hLeave(); c.renderVals().pick1(); show("leave, pick card 1");
for (let i = 0; i < 5; i++) { c.heroTick(); show("tick"); }
c.renderVals().hToggle(); c.heroTick(); show("user pause + tick");
c.renderVals().hToggle(); show("user play");
doc.hidden = true; c.heroTick(); show("hidden tab + tick");
doc.hidden = false;
const v = c.renderVals(); v.f2.showBefore(); const w = c.renderVals(); console.log("f2 before:", w.f2.bChecked, w.f2.aChecked, w.g2.bo, w.g2.ao, w.c2.bo, w.c2.ao, "|", w.f2.caption);
w.f1.next(); const x = c.renderVals(); console.log("f1 next from rest:", c.state.f1, x.f1.stepLabel, x.f1.live, x.f1.bars.map(b=>b.cur).join(","));
