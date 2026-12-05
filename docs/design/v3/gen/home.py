"""06 Home and 09 Home on a phone: one markup, two board widths."""
import json
from common import *

PR = "https://github.com/firecrawl/firecrawl-mcp-server/pull/"
GH = "https://github.com/hmishra2250"
J = lambda x: json.dumps(x, ensure_ascii=False)

H1 = "margin:0;font-size:clamp(34px,3.9cqi,56px);line-height:1.02;letter-spacing:-.04em;font-weight:600"
H2 = "margin:0;font-size:clamp(28px,2.78cqi,40px);line-height:1.08;letter-spacing:-.03em;font-weight:600"
H3 = "margin:0;font-size:24px;line-height:1.25;letter-spacing:-.02em;font-weight:600"
BODY = "margin:0;font-size:17px;line-height:1.6;color:#3D4D56"
SEC = "padding-top:clamp(80px,8.9cqi,128px);display:flex;flex-direction:column;gap:48px"
C5 = lambda t: f'<span style="font:400 15px {MONO};color:#14232C;background:#E8EEFC;padding:2px 6px;border-radius:4px">{t}</span>'


def spec(text, style=""):
    return f'<sc-if value="{H("specs")}" hint-placeholder-val="{H("false")}"><span class="spec" style="{style}">{text}</span></sc-if>'


def status(kind, text):
    """C4. RUNNING is kept for systems the owner confirms are in use today."""
    if kind == "shipped":
        dot, col = '<span style="width:8px;height:8px;border-radius:50%;background:#14232C"></span>', "#14232C"
    elif kind == "previously":
        dot, col = '<span style="width:8px;height:8px;border-radius:50%;border:1.5px solid #56646C"></span>', "#56646C"
    else:
        dot, col = "", "#56646C"
    return f'<span style="display:inline-flex;align-items:center;gap:8px;{LABEL};color:{col}">{dot}{text}</span>'


def head(index, label, title, link=None, anchor=""):
    """C9: mono index and label, an optional quiet link, the h2."""
    ln = (
        f'<a href="{link[1]}" class="q" style="display:inline-flex;align-items:center;height:44px;padding:0 8px;border-radius:6px;color:#56646C">{link[0]}</a>'
        if link else ""
    )
    return (
        f'<div style="position:relative;display:flex;flex-direction:column;gap:12px">{spec("C9 SECTION HEAD", "left:auto;right:0")}'
        f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;min-height:44px;{LABEL}"><span style="color:#1F43AE">{index} · {label}</span>{ln}</div>'
        f'<h2 style="{H2}">{title}</h2></div>'
    )


def card(i, anchor, label, st, title, line):
    """C12: a work card that is also a tab of the hero figure."""
    return (
        f'<a href="#{anchor}" class="lift rise" onMouseEnter="{H(f"pick{i}")}" onFocus="{H(f"pick{i}")}" '
        f'style="animation-delay:{80 * i}ms;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid {H(f"card{i}.b")}">'
        f'<span aria-hidden="true" style="position:absolute;left:0;right:0;top:0;height:2px;background:#2855D8;transform-origin:left;transform:scaleX({H(f"card{i}.s")});transition:{H(f"card{i}.t")}"></span>'
        f'<span style="display:flex;justify-content:space-between;gap:8px;{LABEL};color:#56646C"><span>{label}</span>{st}</span>'
        f'<b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">{title}</b>'
        f'<span style="font-size:15px;line-height:1.6;color:#3D4D56">{line} <span class="arw">→</span></span></a>'
    )


def row_static(meta, title, text, right):
    return (
        '<div class="r8s" style="display:grid;grid-template-columns:200px minmax(0,1fr) auto;gap:8px 24px;align-items:center;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span class="m" style="{LABEL};color:#56646C">{meta}</span><span style="font-size:17px;line-height:1.6"><b style="font-weight:600">{title}</b> <span style="color:#3D4D56">{text}</span></span>{right}</div>'
    )


def row_link(href, meta, title, text, kind=None):
    k = f'<span class="kd" style="{MICRO};color:#56646C">{kind}</span>' if kind else ""
    cols = "120px minmax(0,1fr) 64px 24px" if kind else "200px minmax(0,1fr) 24px"
    body = f'<span class="tt" style="font-weight:500;transition:color 120ms {INOUT}">{title}</span>' if not text else (
        f'<span style="font-size:17px;line-height:1.6"><b class="tt" style="font-weight:600;transition:color 120ms {INOUT}">{title}</b> <span style="color:#3D4D56">{text}</span></span>'
    )
    return (
        f'<a href="{href}" class="r8" style="display:grid;grid-template-columns:{cols};gap:8px 16px;align-items:center;min-height:56px;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span class="m" style="font:400 12px {MONO};color:#56646C">{meta}</span>{body}{k}<span class="arw">↗</span></a>'
    )


CSS = [
    CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_CHIP, CSS_ROW, CSS_CTL,
    CSS_ND, CSS_ND2, CSS_EDGE, CSS_HEAD, CSS_GRID, CSS_COMPACT, CSS_BAR,
    ".two{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start}.hero{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}",
    "@container page (max-width:899px){.two,.hero,.cards{grid-template-columns:minmax(0,1fr)}.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}",
    "@container page (max-width:599px){.tiles{grid-template-columns:minmax(0,1fr)}.pnl{padding:16px!important}.pnl2{padding:24px!important}.navl,.tlw,.r8 .kd{display:none}.r8,.r8s{grid-template-columns:minmax(0,1fr) auto!important}.r8 .m,.r8s .m{grid-column:1/-1}}",
    CSS_SPEC,
    f".pbar{{transform-origin:left;transform:scaleX(0)}}@supports (animation-timeline:scroll()){{.pbar{{animation:prog linear both;animation-timeline:scroll(root)}}}}.seg{{transition:background-color 120ms {INOUT},color 120ms {INOUT}}}",
    CSS_REDUCE,
]

# Timeline, to scale on a 2013 to 2027 axis: (name, left %, width %, hide label when narrow)
SEGS = [
    ("IIT (BHU)", 3.57, 35.36, False),
    ("Whodat", 39.29, 8.35, True),
    ("Osmo", 47.64, 24.65, False),
    ("Epic!", 72.29, 9.0, True),
    ("Knit", 88.07, 7.14, True),
]
MUDITA = (95.21, 4.29)
FIRECRAWL = (95.21, 2.79)
TICKS = [3.57, 39.29, 47.64, 72.29, 81.29, 88.07, 95.21, 99.5]
YEARS = [("2013", 0, "left"), ("2018", 35.71, "c"), ("2023", 71.43, "c"), ("2026", 92.86, "c")]

TILES = [
    ["AGENTS AND TOOLS", "Coding agents, MCP servers, CLIs, SDKs and the harnesses that test them.", "2026 · Mudita Studios, Firecrawl", [5, 6]],
    ["LLM PIPELINES", "I designed the AI pipeline of Knit's research platform; reports that took 2-3 days now take under an hour.", "2025 to 2026 · Knit", [4]],
    ["SEARCH AND RECOMMENDATIONS", "Search and recommendations for a children's reading app, and their ML platform.", "2023 to 2024 · Epic! for Kids", [3]],
    ["COMPUTER VISION", "Worksheet recognition for a kids' learning product, and feature detection for augmented reality.", "2018 to 2023 · Osmo, Whodat", [1, 2]],
    ["RESEARCH", "Computer Science. SN Bose Scholar, with a research internship at UC Berkeley under Professor Dawn Song.", "2013 to 2018 · IIT (BHU) Varanasi", [0]],
    ["LOCAL AI AND HARDWARE", "A 35B model on an 8 GB laptop GPU, a local NVR console, dictation for Linux.", "2026 · on the side", []],
]


def timeline():
    seg = lambda i, name, left, w, hide: (
        f'<span class="seg" style="position:absolute;top:0;bottom:0;left:{left}%;width:{w}%;border-radius:2px;background:{H(f"sg{i}.bg")};color:{H(f"sg{i}.c")};display:flex;align-items:center;padding-left:8px;overflow:hidden;white-space:nowrap;font-size:12px;font-weight:500">'
        f'<span class="{"tlw" if hide else ""}">{name}</span></span>'
    )
    lane_a = "".join(seg(i, *s) for i, s in enumerate(SEGS))
    lane_a += f'<span class="seg" title="Mudita Studios" style="position:absolute;top:0;bottom:0;left:{MUDITA[0]}%;width:{MUDITA[1]}%;border-radius:2px;background:{H("sg6.bg")}"></span>'
    ticks = "".join(f'<span style="position:absolute;top:0;left:{t}%;width:1px;height:6px;background:#56646C"></span>' for t in TICKS)
    years = "".join(
        f'<span style="position:absolute;top:8px;left:{x}%;{"" if a == "left" else "transform:translateX(-50%);"}font:400 12px {MONO};color:#56646C">{y}</span>'
        for y, x, a in YEARS
    )
    return (
        f'<div role="img" aria-label="Timeline, to scale: IIT (BHU) 2013 to 2018, Whodat 2018 to 2019, Osmo 2019 to 2023, Epic! for Kids 2023 to 2024, Knit 2025 to 2026, then Firecrawl and Mudita Studios side by side from May 2026." style="position:relative;display:flex;flex-direction:column;gap:4px">'
        + spec("C15 TIMELINE · TO SCALE, 2013 TO 2027", "top:-24px")
        + f'<div style="position:relative;height:16px"><span class="ml" style="position:absolute;right:.5%;color:#56646C">MUDITA STUDIOS ↓</span></div>'
        + '<div style="position:relative;height:32px"><span aria-hidden="true" style="position:absolute;left:0;right:0;top:50%;height:1px;background:repeating-linear-gradient(90deg,rgba(20,35,44,.28) 0 4px,transparent 4px 8px)"></span>'
        + lane_a + "</div>"
        + f'<div style="position:relative;height:16px"><span class="seg" style="position:absolute;top:4px;height:8px;left:{FIRECRAWL[0]}%;width:{FIRECRAWL[1]}%;border-radius:2px;background:{H("sg5.bg")}"></span>'
        + f'<span class="ml" style="position:absolute;top:0;right:calc({100 - FIRECRAWL[0]:.2f}% + 8px);color:#56646C">FIRECRAWL →</span></div>'
        + f'<div style="position:relative;height:32px;border-top:1px solid rgba(20,35,44,.18)">{ticks}{years}</div>'
        + "</div>"
    )


def build(P, preview_w, preview_h, fold, fold_label, title):
    hero_fig = (
        f'<div id="{P}-fig0" class="ink pnl" onMouseEnter="{H("hEnter")}" onMouseLeave="{H("hLeave")}" onFocus="{H("hFocusIn")}" onBlur="{H("hFocusOut")}" '
        'style="position:relative;background:#0E1A21;border-radius:12px;padding:32px;display:flex;flex-direction:column;gap:16px;color:#E6ECEF">'
        + spec("FIG. 0 · FORMS FROM 05, COMPACT · THE ONLY AUTOPLAY")
        + f'<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;{LABEL};color:#8FA1AB"><span>{H("hLabel")}</span>'
        f'<span style="display:inline-flex;align-items:center;gap:8px">{status_dot("h")}'
        f'<button type="button" class="ctl" onClick="{H("hToggle")}" aria-label="{H("hAria")}" style="height:44px;min-width:72px;padding:0 12px;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font:500 14px Geist,sans-serif;letter-spacing:0">{H("hBtn")}</button></span></div>'
        f'<div class="fig" role="img" aria-label="{H("hDesc")}" style="min-height:200px;display:flex;flex-direction:column;justify-content:center">'
        f'<sc-if value="{H("isS0")}" hint-placeholder-val="{H("true")}">{flow_html("hf")}</sc-if>'
        f'<sc-if value="{H("isS1")}" hint-placeholder-val="{H("false")}">{ba_html("hb")}</sc-if>'
        f'<sc-if value="{H("isS2")}" hint-placeholder-val="{H("false")}">{loop_html("hl")}</sc-if></div>'
        f'<div aria-hidden="true" style="display:flex;gap:4px"><sc-for list="{H("hBars")}" as="b" hint-placeholder-count="6"><span style="flex:1;height:4px;border-radius:2px;background:{H("b.c")};transition:background-color 320ms {INOUT}"></span></sc-for></div>'
        f'<p style="margin:0;min-height:24px;font-size:15px;line-height:1.6;color:#E6ECEF">{H("hCaption")}</p>'
        "</div>"
    )

    hero = (
        '<section style="padding-top:48px">'
        '<div class="hero">'
        '<div style="position:relative;display:flex;flex-direction:column;justify-content:center;gap:24px">'
        + spec("C16 IDENTITY", "top:-20px")
        + '<div style="display:flex;align-items:center;gap:12px"><img src="/_blob/2e70a4fc5c7a4072d5dafbc2f9396814" alt="Himadri Mishra" style="width:48px;height:48px;border-radius:12px;object-fit:cover">'
        f'<div style="display:flex;flex-direction:column;gap:4px"><b style="font-size:15px;line-height:1.25;font-weight:600">Himadri Mishra</b><span style="{LABEL};color:#56646C">AI ENGINEER · REMOTE, INDIA</span></div></div>'
        f'<h1 style="{H1};max-width:20ch">I build agents, and the MCP servers, CLIs and SDKs they run on.</h1>'
        '<div style="display:flex;flex-direction:column;gap:16px">'
        '<p style="margin:0;font-size:clamp(17px,1.46cqi,21px);line-height:1.5;color:#3D4D56;max-width:52ch">I build AI products at Mudita Studios and write Agent Experience, a guide to how agents use software. Before that, Firecrawl (YC S22); before agents, production ML since 2018.</p>'
        f'<p style="margin:0;font-size:15px;line-height:1.6;color:#56646C;max-width:64ch">Last shipped: Firecrawl\'s hosted MCP server, rebuilt so agents load half the tool-metadata tokens with no drop in task success, in a <a class="tl" href="{PR}340" style="color:#14232C">paired A/B test ↗</a></p>'
        "</div>"
        '<div style="position:relative;display:flex">'
        + spec("C2 PRIMARY · THE ONLY FILLED BUTTON")
        + '<a href="#work" class="btn" style="height:48px;padding:0 24px;display:inline-flex;align-items:center;gap:8px;border-radius:6px;background:#2855D8;color:#fff;font-weight:500;font-size:15px">See the three systems <span aria-hidden="true">↓</span></a></div>'
        "</div>"
        + hero_fig
        + "</div>"
        '<nav aria-label="The three systems" class="cards" style="position:relative;margin-top:32px">'
        + spec("C12 WORK CARDS · TABS OF FIG. 0 · RISE ONCE, 80MS APART")
        + card(0, "coding-agent", "01 · MUDITA STUDIOS", status("date", "SINCE MAY 2026"), "A coding agent for Slack and Jira", "A ticket in, a draft pull request out.")
        + card(1, "hosted-mcp", "02 · FIRECRAWL", status("shipped", "SHIPPED"), "The hosted MCP server, rebuilt", "Sign-in that works, half the tokens.")
        + card(2, "harness", "03 · FIRECRAWL", status("previously", "PREVIOUSLY"), "The Agent Experience harness", "Real agents test every release.")
        + "</nav></section>"
    )

    rec1 = (
        '<article id="coding-agent" class="two" style="position:relative">'
        + spec("C13 RECORD", "top:-24px")
        + '<div style="display:flex;flex-direction:column;gap:16px">'
        + status("date", "MUDITA STUDIOS · SINCE MAY 2026")
        + f'<h3 style="{H3}">A coding agent that answers Slack and Jira requests with pull requests</h3>'
        f'<p style="{BODY}">Someone asks for a change in Slack or Jira. The agent reads the ticket, works in a fresh sandbox with no credentials, writes the change and its tests, and runs them. A second model that did not write the code reviews the diff and can send it back. Only a patch leaves the sandbox.</p>'
        f'<p style="{BODY}">Then the checks the agent cannot touch: the project\'s tests run again outside the sandbox, pages are checked in a real browser, and a new test must fail on the old code first. The bot cannot merge. A person reviews the draft, and a reply in the same thread updates the same pull request.</p>'
        '<div style="position:relative;display:flex;flex-wrap:wrap;gap:0 8px">' + spec("C3 EVIDENCE") + chip("Resume.dc.html", "Resume, Mudita Studios", "") + "</div>"
        "</div>"
        + '<div style="position:relative">' + spec("FIG. 1 · FLOW FROM 05 · PLAYS ONCE IN VIEW")
        + record_panel(P, "f1", "FIG. 1 · INSIDE THE CODING AGENT", flow_html("g1"), FLOW_DESC) + "</div>"
        + "</article>"
    )

    rec2 = (
        '<article id="hosted-mcp" class="two">'
        '<div style="display:flex;flex-direction:column;gap:16px">'
        + status("shipped", "SHIPPED · FIRECRAWL · JULY 2026")
        + f'<h3 style="{H3}">Firecrawl\'s hosted MCP server, rebuilt</h3>'
        f'<p style="{BODY}">The old server took the API key in the URL, and its OAuth flow was wired wrong, so sign-in failed a lot. I rebuilt it on Firecrawl\'s OAuth with two endpoints: one for accounts and one that needs none, so an agent can start without signing up and is told what to do when a tool needs an account.</p>'
        f'<p style="{BODY}">Agents now load {C5("half the tool-metadata tokens")}, and task success stayed the same in a paired A/B test. Firecrawl\'s Claude and Codex connectors run on it.</p>'
        '<div style="display:flex;flex-wrap:wrap;gap:0 8px">'
        + chip(PR + "308", "firecrawl-mcp-server #308") + chip(PR + "340", "firecrawl-mcp-server #340") + chip("https://github.com/firecrawl/firecrawl-docs/pull/1158", "firecrawl-docs #1158")
        + "</div></div>"
        '<div style="position:relative;display:flex;flex-direction:column;gap:24px">'
        + spec("FIG. 2 · BEFORE AND AFTER · C11 MOVES EMPHASIS")
        + record_panel(P, "f2", "FIG. 2 · THE HOSTED MCP SERVER", ba_html("g2"), BA_DESC, toggle_c11("f2"))
        + '<div style="position:relative">' + spec("C14 CHART · TWO BARS PER METRIC") + chart_mcp(P, "c2") + "</div>"
        + "</div></article>"
    )

    rec3 = (
        '<article id="harness" class="two">'
        '<div style="display:flex;flex-direction:column;gap:16px">'
        + status("previously", "PREVIOUSLY · FIRECRAWL · MAY TO SEPTEMBER 2026")
        + f'<h3 style="{H3}">The Agent Experience harness</h3>'
        f'<p style="{BODY}">How Firecrawl found out whether agents could use its tools. Before a release shipped, real coding agents (Claude Code, Codex, Cursor, OpenCode) ran the candidate build against the published one in sandboxes set up like a user\'s, in a paired A/B test.</p>'
        f'<p style="{BODY}">Every tool call, page read and answer was kept raw, and every quote in a weekly report was checked against its run. What the runs found went into the docs, API, MCP server and website, and the next run tested it.</p>'
        '<div style="display:flex;flex-wrap:wrap;gap:0 8px">' + chip(PR + "340", "firecrawl-mcp-server #340") + "</div>"
        "</div>"
        '<div style="position:relative;display:flex;flex-direction:column;gap:24px">'
        + spec("FIG. 3 · LOOP FROM 05")
        + record_panel(P, "f3", "FIG. 3 · INSIDE THE HARNESS", loop_html("g3"), LOOP_DESC)
        + chart_two_prs(P, "c3")
        + "</div></article>"
    )

    also = (
        '<div style="position:relative;display:flex;flex-direction:column">'
        + spec("C8 ROWS · EVIDENCE IN THE RIGHT SLOT")
        + f'<div style="{LABEL};color:#56646C;padding-bottom:12px;border-bottom:1px solid rgba(20,35,44,.18)">ALSO</div>'
        + row_static("MUDITA STUDIOS", "The research product.", "Main engineer on a product whose answers cite their sources: data connectors, the test harness and release gates.", chip("Resume.dc.html", "Resume", ""))
        + row_static("FIRECRAWL · RECOVERY", "Errors an agent can act on.", "A spent limit or a wrong key now returns what to do next instead of ending the task.", chip(PR + "365", "#365"))
        + "</div>"
    )

    work = (
        f'<section id="work" style="{SEC};gap:96px">'
        + head("01", "SELECTED WORK", "Three systems, each shown running.", ("ALL MERGED PULL REQUESTS ↗", "https://github.com/pulls?q=is%3Apr+author%3Ahmishra2250+org%3Afirecrawl+is%3Amerged"))
        + rec1 + rec2 + rec3 + also + "</section>"
    )

    bg = (
        f'<section id="background" style="{SEC}">'
        + head("02", "BACKGROUND", "Production ML since 2018, before agents.")
        + timeline()
        + '<div style="position:relative;display:flex;flex-direction:column;gap:16px">'
        + spec("C7 CAPABILITY TILES · CLICK TO LIGHT THE YEARS")
        + f'<div class="tiles"><sc-for list="{H("tiles")}" as="k" hint-placeholder-count="6">'
        f'<button type="button" class="lift" onClick="{H("k.pick")}" aria-pressed="{H("k.pressed")}" style="text-align:left;padding:24px;border-radius:12px;background:#fff;border:1px solid {H("k.border")};display:flex;flex-direction:column;gap:8px;color:#14232C;font:inherit">'
        f'<span style="{LABEL};color:#14232C">{H("k.label")}</span><span style="font-size:15px;line-height:1.6;color:#3D4D56">{H("k.text")}</span><span style="font:400 12px {MONO};color:#56646C">{H("k.meta")}</span></button>'
        "</sc-for></div>"
        '<a href="Resume.dc.html" style="align-self:flex-start;display:inline-flex;align-items:center;height:44px;color:#1F43AE;font-weight:500;font-size:15px">Every role and date is on the resume →</a>'
        "</div></section>"
    )

    writing = (
        f'<section id="writing" class="two" style="padding-top:clamp(80px,8.9cqi,128px)">'
        '<div style="display:flex;flex-direction:column;gap:16px">'
        + head("03", "WRITING", "Agent Experience.")
        + f'<p style="{BODY}">My guide to how agents use software, with an open readiness rubric, an evidence register of 40 public findings, a checker with 50 rules and a public MCP server.</p>'
        '<a href="https://agentexperience.tech/" style="align-self:flex-start;display:inline-flex;align-items:center;height:44px;color:#1F43AE;font-weight:500;font-size:15px">agentexperience.tech ↗</a>'
        "</div>"
        '<div style="border-top:1px solid rgba(20,35,44,.18)">'
        + row_link("https://agentexperience.tech/insights/what-does-an-ax-engineer-do/", "12 Oct 2026", "What does an AX engineer do?", None, "GUIDE")
        + row_link("https://agentexperience.tech/insights/agent-readiness-scores-compared/", "09 Oct 2026", "Agent readiness scores compared", None, "GUIDE")
        + row_link("https://agentexperience.tech/insights/large-api-surfaces-for-agents/", "30 Sep 2026", "How to expose a 3,000-operation API to agents", None, "GUIDE")
        + "</div></section>"
    )

    side = (
        f'<section id="side" style="{SEC}">'
        + head("04", "ON THE SIDE", "Built on the side.", ("EVERYTHING ON GITHUB ↗", GH))
        + '<div style="position:relative;border-top:1px solid rgba(20,35,44,.18)">'
        + spec("C8 ROWS")
        + '<div class="r8s" style="display:grid;grid-template-columns:200px minmax(0,1fr) auto;gap:8px 24px;align-items:center;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span class="m" style="font:400 12px {MONO};color:#56646C">LOCAL INFERENCE · 2026</span>'
        f'<span style="font-size:17px;line-height:1.6"><a class="tl" href="{GH}/qwen-3.6-35b-consumer-gpu" style="font-weight:600">Qwen3.6-35B on an 8 GB laptop GPU</a> <span style="color:#3D4D56">A 35B model on a laptop GPU at {C5("43 tokens per second")} with 128K context, with launch scripts, a tuning guide and a coding benchmark.</span></span>'
        + chip(f"{GH}/qwen-3.6-35b-consumer-gpu/blob/main/docs/RESULTS.md", "RESULTS.md", "")
        + "</div>"
        + row_link(f"{GH}/talkies", "LINUX · SPEECH · 2026", "Talkies.", "Dictation for Linux: hold a key, speak, and the text is pasted at your cursor. Speech is transcribed on your own machine.")
        + row_link(f"{GH}/cctv-edge", "HARDWARE · VISION · 2026", "cctv-edge.", "A local web console for a Dahua-compatible NVR: live view, Frigate detection and archive backfill, nothing exposed to the internet.")
        + "</div></section>"
    )

    closing = (
        '<section style="padding:clamp(80px,8.9cqi,128px) 0 64px">'
        '<div class="ink pnl2" style="position:relative;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:32px;padding:48px;border-radius:12px;background:#0E1A21;color:#E6ECEF">'
        + spec("C10 CLOSING · THE END OF THE JOURNEY")
        + f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#8FA1AB">THE FULL RECORD</span><span style="{H2};max-width:18ch">Resume, and where I write.</span></div>'
        '<div style="display:flex;flex-direction:column;align-items:flex-start;gap:16px">'
        '<a href="Resume.dc.html" class="btn btnb" style="height:48px;padding:0 24px;display:inline-flex;align-items:center;border-radius:6px;background:#4C7DFF;color:#0E1A21;font-weight:600;font-size:15px">Read the resume →</a>'
        '<div style="display:flex;flex-wrap:wrap;gap:8px;font-size:14px">'
        + "".join(
            f'<a href="{h}" class="ql" style="height:44px;padding:0 12px;display:inline-flex;align-items:center;border-radius:6px;border:1px solid #2B3D47;color:#E6ECEF">{t} ↗</a>'
            for t, h in [("Agent Experience", "https://agentexperience.tech/"), ("GitHub", GH), ("LinkedIn", "https://www.linkedin.com/in/hmishra2250/"), ("X", "https://x.com/hmishra2250")]
        )
        + "</div></div></div></section>"
    )

    header = (
        '<header style="position:sticky;top:0;z-index:20;background:#F6F7F8;border-bottom:1px solid rgba(20,35,44,.12)">'
        + spec("C1 HEADER · OPAQUE, NO BLUR", "top:4px;left:auto;right:8px")
        + '<div style="max-width:1200px;margin:0 auto;padding:0 clamp(20px,4cqi,48px);height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px">'
        '<div style="display:flex;align-items:center;gap:24px">'
        '<a href="#top" aria-label="Home" style="width:44px;height:44px;display:flex;align-items:center;justify-content:center"><span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span></a>'
        '<nav aria-label="Sections" class="navl" style="display:flex;gap:4px;font-size:14px">'
        '<a href="#work" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;background:#ECEEF0;color:#14232C">Work</a>'
        '<a href="#background" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;color:#56646C">Background</a>'
        '<a href="#writing" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;color:#56646C">Writing</a>'
        "</nav></div>"
        '<a href="Resume.dc.html" class="q" style="height:44px;padding:0 16px;display:flex;align-items:center;border-radius:6px;border:1px solid rgba(20,35,44,.28);color:#14232C;font-size:14px;font-weight:500">Resume</a>'
        "</div>"
        '<div aria-hidden="true" style="height:2px;overflow:hidden"><div class="pbar" style="height:2px;background:#14232C"></div></div>'
        "</header>"
    )

    fold_line = (
        f'<sc-if value="{H("specs")}" hint-placeholder-val="{H("false")}"><div aria-hidden="true" style="position:absolute;left:0;right:0;top:{fold}px;z-index:30;display:flex;align-items:center;gap:12px;{MICRO};color:#C2185B;pointer-events:none">'
        f'<span style="flex:1;border-top:1px dashed #C2185B"></span>{fold_label}<span style="width:48px;border-top:1px dashed #C2185B"></span></div></sc-if>'
    )

    body = (
        '<div class="pg">' + fold_line + header
        + '<main id="top" style="max-width:1200px;margin:0 auto;padding:0 clamp(20px,4cqi,48px)">'
        + hero + work + bg + writing + side + closing
        + "</main></div>"
    )

    js = (
        "class Component extends DCLogic {\n"
        "  constructor(props) {\n"
        "    super(props);\n"
        "    this.N = { f1: 6, f2: 3, f3: 6 };\n"
        "    this.LENS = [6, 3, 6];\n"
        "    this.t = {};\n"
        "    this.obs = [];\n"
        "    this.state = { hs: 0, hk: 6, hHover: false, hFocus: false, hUser: false, hVis: true, f1: 6, f1p: false, f1d: false, f2: 3, f2p: false, f2d: false, f3: 6, f3p: false, f3d: false, ch2: false, ch3: false, cap: 0, rm: false };\n"
        "  }\n"
        "  componentDidMount() {\n"
        f"    {JS_REDUCED}\n"
        "    this.setState({ rm, hUser: rm });\n"
        "    this.t.h = setInterval(() => this.heroTick(), 3000);\n"
        f"    this.observe('{P}-fig0', 0.5, (r) => this.setState({{ hVis: r >= 0.5 }}));\n"
        f"    ['f1', 'f2', 'f3'].forEach((k) => this.observe('{P}-' + k, 0.6, (r) => {{ if (r >= 0.6) this.autoOnce(k); }}));\n"
        f"    if (!this.observe('{P}-ch2', 0.3, (r) => {{ if (r >= 0.3) this.setState({{ ch2: true }}); }})) this.setState({{ ch2: true }});\n"
        f"    if (!this.observe('{P}-ch3', 0.3, (r) => {{ if (r >= 0.3) this.setState({{ ch3: true }}); }})) this.setState({{ ch3: true }});\n"
        "  }\n"
        "  heroOn() {\n"
        "    const s = this.state;\n"
        "    return !s.hUser && !s.hHover && !s.hFocus && s.hVis && !(typeof document !== 'undefined' && document.hidden);\n"
        "  }\n"
        "  heroTick() {\n"
        "    if (!this.heroOn()) return;\n"
        "    const s = this.state, n = this.LENS[s.hs];\n"
        "    this.setState({ hk: s.hk >= n ? 0 : s.hk + 1 });\n"
        "  }\n"
        + JS_PLAYER_METHODS
        + "  renderVals() {\n"
        "    const s = this.state;\n"
        + JS_HELPERS
        + f"    const HC = {J(HERO_CAPS)};\n"
        f"    const HR = {J(HERO_REST)};\n"
        f"    const FC = {J(FLOW_CAPS)};\n"
        f"    const BC = {J(BA_CAPS)};\n"
        f"    const LC = {J(LOOP_CAPS)};\n"
        f"    const DESC = {J([FLOW_DESC, BA_DESC, LOOP_DESC])};\n"
        f"    const TILES = {J(TILES)};\n"
        "    const on = this.heroOn();\n"
        "    const n = this.LENS[s.hs], hk = s.hk;\n"
        "    const cardOf = (i) => {\n"
        "      const sel = i === s.hs, len = this.LENS[i];\n"
        "      return { b: sel ? 'rgba(40,85,216,.45)' : 'rgba(20,35,44,.12)', s: sel ? String((Math.min(hk, len) + 1) / (len + 1)) : '0', t: sel && on && hk > 0 ? 'transform 3000ms linear' : 'none' };\n"
        "    };\n"
        "    const pick = (i) => () => { if (this.state.hs !== i) this.setState({ hs: i, hk: this.LENS[i] }); };\n"
        "    const lit = TILES[s.cap][3];\n"
        "    const sg = (i) => ({ bg: lit.indexOf(i) >= 0 ? '#2855D8' : '#ECEEF0', c: lit.indexOf(i) >= 0 ? '#FFFFFF' : '#56646C' });\n"
        "    const f2 = s.f2;\n"
        "    return {\n"
        "      specs: this.props.showSpecs === true,\n"
        "      hLabel: 'FIG. 0 · ' + ['01 · THE CODING AGENT', '02 · THE HOSTED MCP SERVER', '03 · THE HARNESS'][s.hs],\n"
        "      hDesc: DESC[s.hs],\n"
        "      isS0: s.hs === 0, isS1: s.hs === 1, isS2: s.hs === 2,\n"
        "      hf: flow(s.hs === 0 ? hk : 6, on), hb: ba(s.hs === 1 ? hk : 3, on), hl: loop(s.hs === 2 ? hk : 6, on),\n"
        "      hBars: bars(hk, n).map((c) => ({ c })),\n"
        "      hCaption: hk >= n ? HR[s.hs] : HC[s.hs][hk],\n"
        "      h: { status: on ? 'PLAYING' : 'PAUSED', dot: on ? '#6FE3A1' : '#8FA1AB', dotAn: on ? 'pulse 2s ease-in-out infinite' : 'none' },\n"
        "      hBtn: s.hUser ? 'Play' : 'Pause',\n"
        "      hAria: s.hUser ? 'Play the figure' : 'Pause the figure',\n"
        "      hToggle: () => this.setState({ hUser: !this.state.hUser }),\n"
        "      hEnter: () => this.setState({ hHover: true }), hLeave: () => this.setState({ hHover: false }),\n"
        "      hFocusIn: () => this.setState({ hFocus: true }), hFocusOut: () => this.setState({ hFocus: false }),\n"
        "      card0: cardOf(0), card1: cardOf(1), card2: cardOf(2),\n"
        "      pick0: pick(0), pick1: pick(1), pick2: pick(2),\n"
        f"      f1: player('f1', 6, {J([n for n, _ in FLOW_NODES])}, FC, {J(FLOW_REST)}),\n"
        "      g1: flow(s.f1, s.f1p),\n"
        f"      f2: Object.assign(player('f2', 3, {J(BA_STEPS)}, BC, {J(BA_REST)}), {{\n"
        "        thumb: f2 === 0 ? 'translateX(0)' : 'translateX(100%)',\n"
        "        bChecked: f2 === 0 ? 'true' : 'false', aChecked: f2 === 0 ? 'false' : 'true',\n"
        "        bC: f2 === 0 ? '#FFFFFF' : '#8FA1AB', aC: f2 === 0 ? '#8FA1AB' : '#FFFFFF',\n"
        "        showBefore: () => this.go('f2', 0), showAfter: () => this.go('f2', 3)\n"
        "      }),\n"
        "      g2: ba(f2, s.f2p),\n"
        "      c2: { b1: s.ch2 ? 1 : 0, a1: s.ch2 ? 0.5 : 0, b2: s.ch2 ? 1 : 0, a2: s.ch2 ? 1 : 0, bo: f2 === 0 ? 1 : 0.55, ao: f2 === 0 ? 0.55 : 1 },\n"
        f"      f3: player('f3', 6, {J(LOOP_NODES)}, LC, {J(LOOP_REST)}),\n"
        "      g3: loop(s.f3, s.f3p),\n"
        "      c3: { r1: s.ch3 ? 1 : 0, r2: 0, r3: s.ch3 ? 1 : 0, r4: s.ch3 ? 0.667 : 0 },\n"
        "      tiles: TILES.map((k, i) => ({ label: k[0], text: k[1], meta: k[2], pick: () => this.setState({ cap: i }), pressed: i === s.cap ? 'true' : 'false', border: i === s.cap ? '#2855D8' : 'rgba(20,35,44,.12)' })),\n"
        "      sg0: sg(0), sg1: sg(1), sg2: sg(2), sg3: sg(3), sg4: sg(4), sg5: sg(5), sg6: sg(6)\n"
        "    };\n"
        "  }\n"
        "}"
    )
    props = J({"showSpecs": {"editor": "boolean", "default": False, "section": "Review"}, "$preview": {"width": preview_w, "height": preview_h}})
    return doc(title, CSS, body, js, props)


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    open(out + "/Home.dc.html", "w").write(build("h06", 1440, 6600, 790, "FOLD · 1440 × 790", "Home"))
    open(out + "/Mobile.dc.html", "w").write(build("h09", 390, 12400, 700, "FOLD · 390 × 700", "Home on a phone"))
    print("ok")
