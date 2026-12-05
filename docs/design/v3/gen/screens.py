"""07 Case study (proposed) and 08 Resume, built from the same parts as Home."""
import json
from common import *
from home import status, H2, H3, BODY, spec

J = lambda x: json.dumps(x, ensure_ascii=False)
H1 = "margin:0;font-size:clamp(34px,3.9cqi,56px);line-height:1.02;letter-spacing:-.04em;font-weight:600"
LEAD = "margin:0;font-size:clamp(17px,1.46cqi,21px);line-height:1.5;color:#3D4D56"
MAIN = "max-width:1200px;margin:0 auto;padding:0 clamp(20px,4cqi,48px)"


def header(back_label, right=""):
    return (
        '<header style="position:sticky;top:0;z-index:20;background:#F6F7F8;border-bottom:1px solid rgba(20,35,44,.12)">'
        f'<div style="{MAIN};height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px">'
        '<div style="display:flex;align-items:center;gap:16px">'
        '<a href="Home.dc.html" aria-label="Home" style="width:44px;height:44px;display:flex;align-items:center;justify-content:center"><span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span></a>'
        f'<a href="Home.dc.html" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;font-size:14px;color:#56646C">{back_label}</a>'
        f"</div>{right}</div>"
        '<div aria-hidden="true" style="height:2px;overflow:hidden"><div class="pbar" style="height:2px;background:#14232C"></div></div>'
        "</header>"
    )


PBAR = f".pbar{{transform-origin:left;transform:scaleX(0)}}@supports (animation-timeline:scroll()){{.pbar{{animation:prog linear both;animation-timeline:scroll(root)}}}}"

# ======================================================================= 07 Case study

CASE_CSS = [
    CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_CHIP, CSS_ROW, CSS_CTL,
    CSS_ND, CSS_ND2, CSS_EDGE, CSS_HEAD, CSS_GRID, CSS_COMPACT,
    ".two{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start}.facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}.gets{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}",
    "@container page (max-width:899px){.two,.gets{grid-template-columns:minmax(0,1fr)}.facts{grid-template-columns:repeat(2,minmax(0,1fr))}}",
    "@container page (max-width:599px){.facts{grid-template-columns:minmax(0,1fr)}.pnl{padding:16px!important}}",
    CSS_SPEC, PBAR, CSS_REDUCE,
]

RULES = [
    ("No credentials in the sandbox", "Each request gets a fresh sandbox with no keys. The agent cannot commit or push; only a patch leaves."),
    ("A reviewer that did not write it", "A second model reads the diff and can send it back for another pass before anything leaves."),
    ("Checks outside its reach", "The project's tests run again outside the sandbox, pages are checked in a real browser, and a new test must fail on the old code first."),
    ("A person merges", "The bot opens a draft. A reply in the same thread updates the same pull request, so the conversation stays in one place."),
]
GETS = [
    ("Ask where you already work", "Requests start in Slack or Jira, not in a new tool."),
    ("Review, not rework", "A draft arrives with tests that failed before and pass now."),
    ("No keys, no merge rights", "The sandbox holds no credentials, and the bot cannot merge."),
]


def case_study():
    fact = lambda i, label, value: (
        f'<div style="padding:16px {"16px 16px 0" if i == 0 else "16px"};display:flex;flex-direction:column;gap:4px;{"" if i == 0 else "border-left:1px solid rgba(20,35,44,.18)"}">'
        f'<span style="{LABEL};color:#56646C">{label}</span><span style="font-size:17px;line-height:1.6">{value}</span></div>'
    )
    intro = (
        '<section style="padding-top:64px;display:flex;flex-direction:column;gap:24px">'
        + status("date", "MUDITA STUDIOS · SINCE MAY 2026")
        + f'<h1 style="{H1};max-width:20ch">A coding agent that answers Slack and Jira requests with pull requests</h1>'
        f'<p style="{LEAD};max-width:58ch">A ticket in, a draft pull request out. The agent never holds a credential, and nothing it writes reaches a person until checks it cannot touch have passed.</p>'
        '<div class="facts" style="border-top:1px solid rgba(20,35,44,.18);border-bottom:1px solid rgba(20,35,44,.18)">'
        + fact(0, "INPUT", "Slack thread or Jira ticket") + fact(1, "OUTPUT", "Draft pull request") + fact(2, "WHO MERGES", "A person, always")
        + fact(3, "EVIDENCE", chip("Resume.dc.html", "Resume, Mudita Studios", ""))
        + "</div></section>"
    )
    fig = (
        '<section style="position:relative;padding-top:48px">'
        + spec("FIG. 1 · THE SAME FLOW AND PLAYER AS HOME · PLAYS ONCE IN VIEW", "top:36px")
        + record_panel("c07", "f1", "FIG. 1 · INSIDE THE CODING AGENT", flow_html("g1"), FLOW_DESC)
        + "</section>"
    )
    rules = (
        '<section class="two" style="padding-top:128px">'
        '<div style="display:flex;flex-direction:column;gap:12px">'
        f'<span style="{LABEL};color:#1F43AE">01 · THE DECISIONS</span><h2 style="{H2}">Four rules the agent cannot break.</h2>'
        f'<p style="{BODY}">Each one moves trust out of the model and into something it cannot change.</p></div>'
        '<div style="border-top:1px solid rgba(20,35,44,.18)">'
        + "".join(
            '<div style="display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;padding:24px 0;border-bottom:1px solid rgba(20,35,44,.18)">'
            f'<span style="{LABEL};color:#1F43AE;padding-top:4px">0{i + 1}</span><div style="display:flex;flex-direction:column;gap:8px">'
            f'<b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">{t}</b><span style="{BODY}">{d}</span></div></div>'
            for i, (t, d) in enumerate(RULES)
        )
        + "</div></section>"
    )
    gets = (
        '<section style="padding-top:128px;display:flex;flex-direction:column;gap:48px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#1F43AE">02 · WHAT A TEAM GETS</span><h2 style="{H2}">What changes for the team.</h2></div>'
        '<div class="gets">'
        + "".join(
            f'<div style="padding:24px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);display:flex;flex-direction:column;gap:8px"><b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">{t}</b><span style="font-size:15px;line-height:1.6;color:#3D4D56">{d}</span></div>'
            for t, d in GETS
        )
        + "</div></section>"
    )
    nxt = (
        '<section style="padding:128px 0 64px">'
        '<a href="Home.dc.html#hosted-mcp" class="lift" style="position:relative;display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);color:#14232C">'
        + spec("C6 WORK CARD · NEXT SYSTEM")
        + f'<span style="display:flex;justify-content:space-between;gap:8px;{LABEL};color:#56646C"><span>NEXT · 02 · FIRECRAWL</span>{status("shipped", "SHIPPED")}</span>'
        '<b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">The hosted MCP server, rebuilt</b>'
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">Sign-in that works, and agents load half the tokens. <span class="arw">→</span></span></a>'
        "</section>"
    )
    body = (
        '<div class="pg" style="min-height:2500px">'
        + header("← All work", f'<span style="{LABEL};color:#56646C">01 OF 03</span>')
        + f'<main style="{MAIN}">' + intro + fig + rules + gets + nxt + "</main></div>"
    )
    js = (
        "class Component extends DCLogic {\n"
        "  constructor(props) {\n"
        "    super(props);\n"
        "    this.N = { f1: 6 };\n"
        "    this.t = {};\n"
        "    this.obs = [];\n"
        "    this.state = { f1: 6, f1p: false, f1d: false, rm: false };\n"
        "  }\n"
        "  componentDidMount() {\n"
        f"    {JS_REDUCED}\n"
        "    this.setState({ rm });\n"
        "    this.observe('c07-f1', 0.6, (r) => { if (r >= 0.6) this.autoOnce('f1'); });\n"
        "  }\n"
        + JS_PLAYER_METHODS
        + "  renderVals() {\n"
        "    const s = this.state;\n"
        + JS_HELPERS
        + "    return {\n"
        "      specs: this.props.showSpecs === true,\n"
        f"      f1: player('f1', 6, {J([n for n, _ in FLOW_NODES])}, {J(FLOW_CAPS)}, {J(FLOW_REST)}),\n"
        "      g1: flow(s.f1, s.f1p)\n"
        "    };\n"
        "  }\n"
        "}"
    )
    props = J({"showSpecs": {"editor": "boolean", "default": False, "section": "Review"}, "$preview": {"width": 1440, "height": 2500}})
    return doc("Case study: the coding agent", CASE_CSS, body, js, props)


# ======================================================================= 08 Resume

RESUME_CSS = [
    CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_ROW,
    ".two{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:start}@container page (max-width:899px){.two{grid-template-columns:minmax(0,1fr)}}",
    CSS_SPEC, PBAR, CSS_REDUCE,
]

ROLES = [
    ("AI Product Engineer · Mudita Studios", "MAY 2026 TO NOW"),
    ("Agent Experience Engineer · Firecrawl", "MAY TO SEPTEMBER 2026"),
    ("Senior AI Engineer · Knit", "MAY 2025 TO APRIL 2026"),
    ("Senior Research Engineer · Epic! for Kids", "FEBRUARY 2023 TO MAY 2024"),
    ("Senior Research Engineer · Osmo", "SEPTEMBER 2019 TO FEBRUARY 2023"),
    ("Deep Learning Engineer · Whodat", "JULY 2018 TO AUGUST 2019"),
    ("IIT (BHU) Varanasi · Computer Science", "2013 TO 2018"),
]


def resume():
    lines = "".join(
        f'<div style="height:{h}px;width:{w}%;background:{c};border-radius:2px;{m}"></div>'
        for h, w, c, m in [
            (24, 52, "#14232C", ""), (12, 70, "#ECEEF0", ""), (8, 80, "#ECEEF0", "margin-bottom:12px"),
            (12, 26, "#3D4D56", ""), (8, 100, "#ECEEF0", ""), (8, 92, "#ECEEF0", "margin-bottom:12px"),
            (12, 30, "#3D4D56", ""), (8, 96, "#ECEEF0", ""), (8, 88, "#ECEEF0", ""), (8, 94, "#ECEEF0", ""),
            (8, 72, "#ECEEF0", ""), (8, 90, "#ECEEF0", ""), (8, 84, "#ECEEF0", ""), (8, 96, "#ECEEF0", ""), (8, 64, "#ECEEF0", ""),
        ]
    )
    page = (
        '<figure style="position:relative;margin:0;background:#ECEEF0;border-radius:12px;padding:clamp(20px,4cqi,48px);display:flex;justify-content:center">'
        + spec("PAGE IMAGE · SQUARE, HAIRLINE, NO SHADOW")
        + '<div style="width:100%;max-width:620px;aspect-ratio:2000/2829;background:#fff;border:1px solid rgba(20,35,44,.12);padding:8% 7%;display:flex;flex-direction:column;gap:12px;position:relative">'
        + lines
        + f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);padding:8px 12px;border-radius:6px;background:#14232C;color:#fff;font:400 12px {MONO};white-space:nowrap">PAGE IMAGE · resume-1.png</div>'
        "</div></figure>"
    )
    roles = "".join(
        '<div style="position:relative;display:flex;flex-direction:column;gap:4px">'
        f'<span style="position:absolute;left:-24px;top:6px;width:12px;height:12px;border-radius:50%;{"background:#14232C" if i < 2 else "background:#F6F7F8;border:2px solid #56646C"};box-shadow:0 0 0 4px #F6F7F8"></span>'
        f'<b style="font-size:17px;line-height:1.5;font-weight:600">{r}</b><span style="font:400 12px {MONO};color:#56646C">{d}</span></div>'
        for i, (r, d) in enumerate(ROLES)
    )
    aside = (
        '<aside style="position:sticky;top:96px;display:flex;flex-direction:column;gap:24px">'
        f'<span style="{LABEL};color:#56646C">AT A GLANCE</span>'
        '<div style="position:relative;padding-left:24px;display:flex;flex-direction:column;gap:24px">'
        '<div style="position:absolute;left:5px;top:8px;bottom:8px;width:2px;background:#ECEEF0"></div>'
        + roles + "</div>"
        '<a href="Home.dc.html#work" class="lift" style="display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;border:1px solid rgba(20,35,44,.12);background:#fff;color:#14232C">'
        f'<span style="{LABEL};color:#56646C">THE THREE SYSTEMS</span>'
        '<b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">See each one running, on the home page</b>'
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">The coding agent, the hosted MCP server and the harness. <span class="arw">→</span></span></a>'
        "</aside>"
    )
    body = (
        '<div class="pg" style="min-height:1360px">'
        + header("← Home")
        + f'<main style="{MAIN};padding-top:64px;padding-bottom:96px;display:flex;flex-direction:column;gap:48px">'
        '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#1F43AE">RESUME</span><h1 style="{H1}">The one-page resume.</h1></div>'
        '<div style="display:flex;align-items:center;gap:16px;flex-wrap:wrap">'
        '<a href="#" class="btn" style="height:48px;padding:0 24px;display:flex;align-items:center;gap:8px;border-radius:6px;background:#2855D8;color:#fff;font-weight:500;font-size:15px">Download the resume <span aria-hidden="true">↓</span></a>'
        '<a href="#" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;color:#14232C;font-weight:500;font-size:15px">Two-page CV ↗</a>'
        "</div></div>"
        '<div class="two">' + page + aside + "</div>"
        "</main></div>"
    )
    js = "class Component extends DCLogic {\n  renderVals() { return { specs: this.props.showSpecs === true }; }\n}"
    props = J({"showSpecs": {"editor": "boolean", "default": False, "section": "Review"}, "$preview": {"width": 1440, "height": 1360}})
    return doc("Resume", RESUME_CSS, body, js, props)


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    open(out + "/CaseStudy.dc.html", "w").write(case_study())
    open(out + "/Resume.dc.html", "w").write(resume())
    print("ok")
