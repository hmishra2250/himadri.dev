"""06 and 09: Home, the map. Direction B, adopted on 6 December 2026.

A static frame of the whole page at 1440 (board 06) and at 390 (board 09):
FIG. 0 maps where each system sits on an agent's path, its three marks are the
work cards, and each record below opens with the map in miniature. The spec
layer (showSpecs) names each part. The site in src/ follows these boards.
"""
import re
from common import *
from home import status, timeline, spec, PR, GH, TILES
import json

J = lambda x: json.dumps(x, ensure_ascii=False)

MAIN = "max-width:1200px;margin:0 auto;padding:0 48px"
H1 = "margin:0;font-size:56px;line-height:1.02;letter-spacing:-.04em;font-weight:600"
H2 = "margin:0;font-size:40px;line-height:1.1;letter-spacing:-.03em;font-weight:600"
H3 = "margin:0;font-size:24px;line-height:1.25;letter-spacing:-.02em;font-weight:600"
H3L = "margin:0;font-size:32px;line-height:1.15;letter-spacing:-.03em;font-weight:600"
TITLE = "font-size:20px;line-height:1.3;letter-spacing:-.015em;font-weight:600"
BODY = "margin:0;font-size:17px;line-height:1.6;color:#3D4D56"
LEADS = "margin:0;font-size:21px;line-height:1.5;color:#3D4D56"
SMALL = "margin:0;font-size:15px;line-height:1.6;color:#3D4D56"
PORTRAIT = "/_blob/2e70a4fc5c7a4072d5dafbc2f9396814"
SPEC = "#C2185B"
AMBER, COBALT = "#D9A55B", "#2855D8"
NAME = "Himadri Mishra"

MCP_CHIPS = [
    (PR + "308", "firecrawl-mcp-server #308"),
    (PR + "332", "firecrawl-mcp-server #332"),
    (PR + "363", "firecrawl-mcp-server #363"),
    ("https://github.com/firecrawl/firecrawl-docs/pull/1158", "firecrawl-docs #1158"),
    (PR + "340", "firecrawl-mcp-server #340"),
]
HARNESS_CHIPS = [("https://github.com/firecrawl/skills/pull/10", "skills #10"), (PR + "240", "firecrawl-mcp-server #240")]

GUIDES = [
    ("12 OCT 2026", "What does an AX engineer do?"),
    ("09 OCT 2026", "Agent readiness scores compared"),
    ("30 SEP 2026", "How to expose a 3,000-operation API to agents"),
]
SIDE = [
    ("Talkies", "Dictation for Linux: hold a key, speak, and the text is pasted at your cursor."),
    ("Qwen3.6-35B on an 8 GB laptop GPU", "43 tokens per second with 128K context, with scripts and a benchmark."),
    ("cctv-edge", "A local web console for an NVR, with nothing exposed to the internet."),
]


# ---------------------------------------------------------------- word count


def words(html):
    """Visible words, counted the same way for every board: spec notes and holes left out."""
    html = re.sub(r'<sc-if value="\{\{ specs \}\}".*?</sc-if>', " ", html, flags=re.S)
    html = re.sub(r'<span class="spec"[^>]*>.*?</span>', " ", html)
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"\{\{[^}]*\}\}", " ", html).replace("&amp;", "&")
    return len([w for w in html.split() if re.search(r"[A-Za-z0-9]", w)])


# ---------------------------------------------------------------- shared pieces


def fold(y=790, label="FOLD · 1440 × 790"):
    return (
        f'<div aria-hidden="true" style="position:absolute;left:0;right:0;top:{y}px;z-index:30;display:flex;align-items:center;gap:12px;{MICRO};color:{SPEC};pointer-events:none">'
        f'<span style="flex:1;border-top:1px dashed {SPEC}"></span>{label}<span style="width:48px;border-top:1px dashed {SPEC}"></span></div>'
    )


def note(text, style=""):
    return f'<span class="spec" style="{style}">{text}</span>'




def header(counter=None):
    anchors = "".join(
        f'<span style="height:44px;display:inline-flex;align-items:center;padding:0 12px;border-radius:6px;font-size:15px;color:{"#14232C" if i == 0 else "#56646C"};background:{"#ECEEF0" if i == 0 else "transparent"}">{a}</span>'
        for i, a in enumerate(["Work", "Background", "Writing"])
    )
    right = '<span style="height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:6px;border:1px solid rgba(20,35,44,.28);font-size:15px;font-weight:500">Resume</span>'
    bar = ""
    if counter:
        i, n = counter
        right = f'<span style="display:inline-flex;align-items:center;gap:24px"><span style="font:500 12px {MONO};letter-spacing:.08em;color:#56646C">{i:02d} / {n:02d}</span>{right}</span>'
        bar = f'<span style="position:absolute;left:0;bottom:-1px;height:2px;width:{i / n * 100:.1f}%;background:{COBALT}"></span>'
    return (
        f'<header style="position:relative;background:#F6F7F8;border-bottom:1px solid rgba(20,35,44,.12)">{bar}<div style="{MAIN};height:64px;display:flex;align-items:center;justify-content:space-between">'
        '<div style="display:flex;align-items:center;gap:24px"><span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span>'
        f'<nav style="display:flex;gap:4px">{anchors}</nav></div>{right}</div></header>'
    )


def identity(role):
    return (
        f'<div style="display:flex;align-items:center;gap:12px"><img src="{PORTRAIT}" alt="{NAME}" style="width:48px;height:48px;border-radius:12px;object-fit:cover">'
        f'<div style="display:flex;flex-direction:column;gap:2px"><b style="font-size:15px;font-weight:600">{NAME}</b><span style="{LABEL};color:#56646C">{role}</span></div></div>'
    )


def button(text):
    return f'<span class="btn" style="align-self:flex-start;flex:none;height:48px;display:inline-flex;align-items:center;gap:8px;padding:0 24px;border-radius:6px;background:{COBALT};color:#FFFFFF;font-size:15px;font-weight:500;white-space:nowrap">{text}</span>'


def chips(items):
    return '<div style="display:flex;flex-wrap:wrap;column-gap:8px">' + "".join(chip(h, t) for h, t in items) + "</div>"


def resume_chip():
    return (
        '<a href="/resume" class="chip" style="display:inline-flex;align-items:center;height:44px">'
        f'<span class="cv" style="display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 12px;border-radius:6px;border:1px solid rgba(20,35,44,.18);background:#fff;font:400 12px {MONO};color:#14232C">Resume, Mudita Studios <span style="color:#56646C">→</span></span></a>'
    )


def bars(k, n, gap=4, h=4):
    c = lambda i: "#8FA1AB" if (k >= n or i < k) else ("#4C7DFF" if i == k else "#55697A")
    return f'<div style="display:flex;gap:{gap}px">' + "".join(f'<span style="flex:1;height:{h}px;border-radius:2px;background:{c(i)}"></span>' for i in range(n)) + "</div>"


def live(text="PLAYING"):
    return f'<span style="display:inline-flex;align-items:center;gap:8px;color:#6FE3A1"><span style="width:8px;height:8px;border-radius:50%;background:#6FE3A1"></span>{text}</span>'


def ctl(text, w=88):
    return f'<span style="height:44px;min-width:{w}px;padding:0 16px;display:inline-flex;align-items:center;justify-content:center;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font-size:14px;font-weight:500;letter-spacing:0">{text}</span>'


def toggle():
    return (
        '<div role="radiogroup" style="position:relative;display:flex;padding:4px;border-radius:8px;background:#16252E;border:1px solid #2B3D47">'
        '<span style="position:absolute;top:4px;bottom:4px;left:50%;width:calc(50% - 4px);border-radius:6px;background:#2B3D47"></span>'
        '<span style="position:relative;height:36px;width:80px;display:flex;align-items:center;justify-content:center;font-size:14px;letter-spacing:0;color:#8FA1AB">Before</span>'
        '<span style="position:relative;height:36px;width:80px;display:flex;align-items:center;justify-content:center;font-size:14px;letter-spacing:0;color:#FFFFFF">After</span></div>'
    )


def panel(label, form, k, n, caption=None, right=None, playing=True, pad=32, extra=""):
    """C5: an ink figure panel paused on step k, with its controls and caption."""
    cap = ""
    if caption:
        step = "AT REST · EVERY STEP SHOWN" if k >= n else f"STEP {k + 1} OF {n}"
        cap = f'<p style="margin:0;font-size:15px;line-height:1.6;color:#E6ECEF"><span style="{MICRO};color:#8FA1AB;display:block;margin-bottom:4px">{step}</span>{caption}</p>'
    ctrl = (
        '<div style="display:flex;align-items:center;gap:16px;border-top:1px solid #2B3D47;padding-top:16px">'
        f'<div style="display:flex;gap:8px">{ctl("Pause" if playing else "Play")}{ctl("←", 44)}{ctl("→", 44)}</div>'
        f'<div style="flex:1">{bars(k, n)}</div></div>'
    )
    return (
        f'<div class="ink" style="position:relative;background:#0E1A21;border-radius:12px;padding:{pad}px;display:flex;flex-direction:column;gap:24px;color:#E6ECEF;{extra}">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:44px;{LABEL};color:#8FA1AB"><span>{label}</span>{right if right is not None else live()}</div>'
        f'<div class="fig">{form}</div>' + ctrl + cap + "</div>"
    )


def measure(title, rows, key_w=96):
    """C14, compact: a titled group of thin bars, values at body size."""
    return (
        f'<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:15px;line-height:1.5;color:#14232C">{title}</span>'
        + "".join(
            f'<div style="display:grid;grid-template-columns:{key_w}px minmax(0,1fr) 64px;gap:12px;align-items:center"><span style="{MICRO};color:#56646C">{k}</span>'
            f'<div style="height:8px;border-radius:2px;background:#ECEEF0;overflow:hidden"><div style="height:8px;width:{v * 100:.0f}%;border-radius:2px;background:{c}"></div></div>'
            f'<span style="font:400 12px {MONO};color:{"#8A5E0E" if c == AMBER else "#1F43AE"};text-align:right">{t}</span></div>'
            for k, v, t, c in rows
        )
        + "</div>"
    )


MCP_MEASURES = (
    measure("Tool-metadata tokens", [("BEFORE", 1, "baseline", AMBER), ("AFTER", .5, "half", COBALT)], 64)
    + measure("Task success", [("BEFORE", 1, "baseline", AMBER), ("AFTER", 1, "same", COBALT)], 64)
)
HARNESS_MEASURES = (
    measure("Agents that reached the new paper index, 48 runs each", [("WITH SKILL", 1, "100%", COBALT), ("WITHOUT", 0, "0%", COBALT)])
    + measure("Runs that used Firecrawl search, 15 each", [("CLAUDE CODE", 1, "100%", COBALT), ("CODEX", .67, "67%", COBALT)])
)


def sec_head(index, label, title, link=None):
    ln = f'<span style="{LABEL};color:#56646C">{link} ↗</span>' if link else ""
    return (
        '<div style="display:flex;flex-direction:column;gap:12px">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;min-height:44px;{LABEL}"><span style="color:#1F43AE">{index} · {label}</span>{ln}</div>'
        f'<h2 style="{H2}">{title}</h2></div>'
    )


def row(meta, title, text="", end="↗", meta_w=160):
    """C8: a hairline row; the title in weight, the text after it."""
    body = f'<b class="tt" style="font-weight:600">{title}</b>' + (f' <span style="color:#3D4D56">{text}</span>' if text else "")
    return (
        f'<div class="r8" style="display:grid;grid-template-columns:{meta_w}px minmax(0,1fr) 24px;gap:8px 24px;align-items:baseline;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span style="{LABEL};color:#56646C">{meta}</span><span style="font-size:17px;line-height:1.6">{body}</span><span class="arw">{end}</span></div>'
    )


def rows(items, meta_w=160, end="↗"):
    return '<div style="border-top:1px solid rgba(20,35,44,.18)">' + "".join(row(m, t, x, end, meta_w) for m, t, x in items) + "</div>"


def plain_timeline():
    return timeline().replace(spec("C15 TIMELINE · TO SCALE, 2013 TO 2027", "top:-24px"), "")


def closing(title="Resume, and where I write."):
    links = "".join(
        f'<span style="height:44px;display:inline-flex;align-items:center;padding:0 12px;border-radius:6px;border:1px solid #2B3D47;color:#E6ECEF;font-size:14px">{t} ↗</span>'
        for t in ["Agent Experience", "GitHub", "LinkedIn", "X"]
    )
    return (
        f'<div class="ink" style="background:#0E1A21;border-radius:12px;padding:48px;display:flex;justify-content:space-between;align-items:center;gap:32px;color:#E6ECEF">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#8FA1AB">THE FULL RECORD</span><h2 style="{H2};color:#E6ECEF">{title}</h2></div>'
        '<div style="display:flex;flex-direction:column;align-items:flex-end;gap:16px">'
        '<span class="btnb" style="height:48px;display:inline-flex;align-items:center;padding:0 24px;border-radius:6px;background:#9DB6FF;color:#0E1A21;font-size:15px;font-weight:500">Read the resume →</span>'
        f'<div style="display:flex;gap:8px">{links}</div></div></div>'
    )


CSS_OPT = (
    ".spec{position:absolute;z-index:5;padding:2px 6px;border-radius:4px;background:#C2185B;color:#fff;"
    + MICRO
    + ";white-space:nowrap;pointer-events:none}.spread>div{flex-direction:row!important;gap:0!important}.spread>div>div{flex:1;padding:0 24px}"
    ".spread>div>div:first-child{padding-left:0;border-right:1px solid #2B3D47}.big .ff,.big .fl{--g:64px;--r:72px}.big .nd{min-height:72px;padding:16px}.big .nd b{font-size:17px}"
    ".r8{transition:background-color 120ms " + INOUT + "}.r8:hover{background:#ECEEF0}.r8:hover .tt{color:#1F43AE}"
)
CSS = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_CHIP, CSS_CTL] + FIG_CSS + [CSS_BAR, CSS_OPT]


# ======================================================================= FIG. 0, its marks, the chapter mark


LIT_N = "border-color:#3A4E59;background:#16252E;color:#C9D3D8"
ACT_N = "border-color:#4C7DFF;background:#16254A;box-shadow:0 0 0 4px rgba(76,125,255,.18);color:#FFFFFF"
NEXT_N = "border-color:#2B3D47;background:#111F27;color:#8FA1AB"


def map_fig(active=0):
    """FIG. 0, new: a generic agent path, with each system marked where it sits. States paused on mark 01."""
    st = {"lit": (LIT_N, "#8FA1AB"), "act": (ACT_N, "#9DB6FF"), "next": (NEXT_N, "#8FA1AB")}

    def nd(col, name, sub, s):
        return f'<div class="nd" style="grid-column:{col};grid-row:2;{st[s][0]}"><b>{name}</b><small style="color:{st[s][1]}">{sub}</small></div>'

    def edge(col, label, s):
        ln, hc, lc = {
            "act": ("background:repeating-linear-gradient(90deg,#4C7DFF 0 6px,transparent 6px 12px);animation:dr 1s linear infinite", "#4C7DFF", "#9DB6FF"),
            "lit": ("background:#8FA1AB", "#8FA1AB", "#8FA1AB"),
            "next": ("background:#55697A", "#55697A", "#8FA1AB"),
        }[s]
        return (
            f'<div style="grid-column:{col};grid-row:2;align-self:center;position:relative;padding:0 4px">'
            f'<div class="eh"><span class="ln" style="{ln}"></span><span class="hd hr" style="color:{hc}"></span></div>'
            f'<span class="ml" style="position:absolute;left:0;right:0;bottom:16px;text-align:center;color:{lc}">{label}</span></div>'
        )

    def pin(n, on):
        s = f"background:{COBALT};color:#FFFFFF;border:1px solid #4C7DFF;box-shadow:0 0 0 4px rgba(76,125,255,.18)" if on else "background:#0E1A21;color:#C9D3D8;border:1px solid #55697A"
        return f'<span style="position:relative;z-index:2;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;font:500 12px {MONO};{s}">{n}</span>'

    order = ["lit", "act", "next", "next", "next", "next", "next"]
    return (
        '<div style="display:grid;grid-template-columns:minmax(0,1fr) 112px minmax(0,1fr) 112px minmax(0,1fr) 112px minmax(0,1fr);grid-template-rows:40px auto 56px">'
        '<div aria-hidden="true" style="grid-column:3/8;grid-row:2/4;margin:-20px -16px 0;border:1px dashed #3A4E59;border-radius:12px"></div>'
        f'<div style="grid-column:3;grid-row:1;display:flex;justify-content:center;align-items:flex-start;padding-top:4px">{pin("01", active == 0)}</div>'
        f'<div style="grid-column:5;grid-row:1;display:flex;justify-content:center;align-items:flex-start;padding-top:4px">{pin("02", active == 1)}</div>'
        + nd(1, "Person", "asks for a change", order[0])
        + edge(2, "REQUEST", order[1])
        + nd(3, "Agent", "plans, calls tools", order[1])
        + edge(4, "TOOL CALL", order[3])
        + nd(5, "Tools", "MCP server · CLI · SDK", order[4])
        + edge(6, "API CALL", order[5])
        + nd(7, "Product", "API, docs, site", order[6])
        + f'<div style="grid-column:3/8;grid-row:3;align-self:center;display:flex;align-items:center;gap:12px;padding-top:8px">{pin("03", active == 2)}'
        '<span class="ml" style="color:#8FA1AB">A HARNESS RUNS REAL AGENTS DOWN THIS PATH FOR EACH RELEASE</span></div>'
        "</div>"
    )


MARKS = [
    ("01 · THE AGENT", "A coding agent for Slack and Jira", "MUDITA STUDIOS · NOW"),
    ("02 · THE TOOLS", "The hosted MCP server, rebuilt", "FIRECRAWL · SHIPPED JULY 2026"),
    ("03 · THE TESTS", "The Agent Experience harness", "FIRECRAWL · PREVIOUSLY"),
]


def legend(active=0):
    item = lambda i, kick, title, meta: (
        '<div style="position:relative;padding-top:16px;display:flex;flex-direction:column;gap:6px">'
        f'<span style="position:absolute;left:0;right:0;top:0;height:2px;border-radius:2px;background:#2B3D47"><span style="display:block;height:2px;width:{40 if i == active else 0}%;border-radius:2px;background:#4C7DFF"></span></span>'
        f'<span style="{MICRO};color:{"#9DB6FF" if i == active else "#8FA1AB"}">{kick}</span>'
        f'<b style="font-size:17px;line-height:1.4;font-weight:600;color:{"#FFFFFF" if i == active else "#C9D3D8"}">{title} <span style="color:#8FA1AB">↓</span></b>'
        f'<span style="{MICRO};color:#8FA1AB">{meta}</span></div>'
    )
    return '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px">' + "".join(item(i, *m) for i, m in enumerate(MARKS)) + "</div>"


def zoom(i):
    """The chapter mark: the map in miniature, with this chapter's part lit."""
    box = lambda on: f'<span style="width:24px;height:12px;border-radius:2px;background:{COBALT if on else "#D7DCE0"}"></span>'
    line = '<span style="width:8px;height:2px;background:#C4CBD0"></span>'
    if i < 2:
        inner = box(False) + line + box(i == 0) + line + box(i == 1) + line + box(False)
    else:
        inner = box(False) + line + f'<span style="display:inline-flex;align-items:center;padding:4px;border:1px dashed {COBALT};border-radius:4px">{box(False)}{line}{box(False)}{line}{box(False)}</span>'
    return f'<span style="display:inline-flex;align-items:center">{inner}</span>'




def map_fig_v(active=0):
    """FIG. 0 under 760px of figure width: the same path, top to bottom, with the pins in a left column."""
    st = {"lit": (LIT_N, "#8FA1AB"), "act": (ACT_N, "#9DB6FF"), "next": (NEXT_N, "#8FA1AB")}

    def nd(r, name, sub, s):
        return f'<div class="nd" style="grid-column:2;grid-row:{r};{st[s][0]}"><b>{name}</b><small class="k" style="color:{st[s][1]}">{sub}</small></div>'

    def edge(r, label, s):
        ln, hc, lc = {
            "act": ("background:repeating-linear-gradient(180deg,#4C7DFF 0 6px,transparent 6px 12px);animation:dd 1s linear infinite", "#4C7DFF", "#9DB6FF"),
            "lit": ("background:#8FA1AB", "#8FA1AB", "#8FA1AB"),
            "next": ("background:#55697A", "#55697A", "#8FA1AB"),
        }[s]
        return (
            f'<div style="grid-column:2;grid-row:{r};display:flex;align-items:center;gap:12px;padding:4px 0 4px 24px">'
            f'<div class="ev" style="height:40px"><span class="ln" style="{ln}"></span><span class="hd hdn" style="color:{hc}"></span></div>'
            f'<span class="ml" style="color:{lc}">{label}</span></div>'
        )

    def pin(n, on, r):
        s = f"background:{COBALT};color:#FFFFFF;border:1px solid #4C7DFF;box-shadow:0 0 0 4px rgba(76,125,255,.18)" if on else "background:#0E1A21;color:#C9D3D8;border:1px solid #55697A"
        place = f"grid-column:1;grid-row:{r};align-self:center;justify-self:center;" if r else ""
        return f'<span style="{place}position:relative;z-index:2;display:inline-flex;align-items:center;justify-content:center;flex:none;width:32px;height:32px;border-radius:50%;font:500 12px {MONO};{s}">{n}</span>'

    order = ["lit", "act", "next", "next", "next", "next", "next"]
    return (
        '<div style="display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:12px;grid-template-rows:auto 48px auto 48px auto 48px auto auto">'
        '<div aria-hidden="true" style="grid-column:1/3;grid-row:3/9;margin:-12px;border:1px dashed #3A4E59;border-radius:12px"></div>'
        + nd(1, "Person", "asks for a change", order[0])
        + edge(2, "REQUEST", order[1])
        + pin("01", active == 0, 3) + nd(3, "Agent", "plans, calls tools", order[1])
        + edge(4, "TOOL CALL", order[3])
        + pin("02", active == 1, 5) + nd(5, "Tools", "MCP server · CLI · SDK", order[4])
        + edge(6, "API CALL", order[5])
        + nd(7, "Product", "API, docs, site", order[6])
        + f'<div style="grid-column:1/3;grid-row:8;display:flex;align-items:center;gap:12px;padding-top:12px">{pin("03", active == 2, 0)}'
        '<span class="ml" style="color:#8FA1AB;white-space:normal">A HARNESS RUNS REAL AGENTS DOWN THIS PATH FOR EACH RELEASE</span></div>'
        "</div>"
    )


FIG0 = "FIG. 0 · WHERE EACH SYSTEM SITS ON AN AGENT'S PATH"
LEDE = "AI engineer since 2018. I build AI products at Mudita Studios and write Agent Experience; before that, Firecrawl (YC S22)."
STATEMENT = "I build agents, the tools they call, and the tests that check both."


def map_panel(narrow, active=0):
    """C17 and C12: FIG. 0 on ink, its controls, then its three marks under a hairline."""
    head = (
        f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 16px;{LABEL};color:#8FA1AB">'
        f'<span>{FIG0}</span><span style="display:flex;align-items:center;gap:16px">{live()}{ctl("Pause")}</span></div>'
    )
    marks = legend(active).replace("repeat(3,minmax(0,1fr));gap:32px", "minmax(0,1fr);gap:16px") if narrow else legend(active)
    return (
        f'<div class="ink" style="position:relative;background:#0E1A21;border-radius:12px;padding:{16 if narrow else 32}px;display:flex;flex-direction:column;gap:24px;color:#E6ECEF">'
        + spec("C17 PATH MAP · FIG. 0 · THE ONLY LOOP" + ("" if narrow else " · A MARK EVERY 3 S, THEN REST"), "top:-9px;left:24px")
        + head
        + f'<div class="fig">{map_fig_v(active) if narrow else map_fig(active)}</div>'
        + f'<div style="position:relative;border-top:1px solid #2B3D47;padding-top:24px">{spec("C12 MAP MARKS · HOVER OR FOCUS SELECTS", "top:-9px;left:0")}{marks}</div>'
        + "</div>"
    )


def hero(narrow):
    main = MAIN.replace("48px", "20px") if narrow else MAIN
    h1 = H1.replace("font-size:56px", "font-size:clamp(34px,3.9vw,56px)") if narrow else H1
    lede = f'<p style="{BODY}">{LEDE}</p>'
    who = f'<div style="position:relative">{spec("C16 IDENTITY", "top:-20px;left:0")}{identity("AI ENGINEER · REMOTE, INDIA")}</div>'
    if narrow:
        row = f'<div style="display:flex;flex-direction:column;align-items:flex-start;gap:16px">{who}{lede}{button("See each part ↓")}</div>'
    else:
        row = f'<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr) auto;gap:48px;align-items:center">{who}{lede}{button("See each part ↓")}</div>'
    return (
        f'<section style="{main};padding-top:32px;display:flex;flex-direction:column;gap:24px">'
        f'<h1 style="{h1}">{STATEMENT}</h1>' + row + map_panel(narrow) + "</section>"
    )


def chart_card(label, body):
    """C14 in the record's text column: a paper card, its label, then the metrics."""
    return (
        f'<div style="position:relative;display:flex;flex-direction:column;gap:24px;padding:24px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">'
        + spec("C14 CHART", "top:-9px;left:12px")
        + f'<span style="{LABEL};color:#56646C">{label}</span>{body}</div>'
    )


def metric(name, rows_):
    return (
        f'<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:15px;line-height:1.6;color:#14232C">{name}</span>'
        + "".join(
            f'<div style="display:grid;grid-template-columns:64px minmax(0,1fr) 72px;gap:16px;align-items:center"><span style="{MICRO};color:#56646C">{k}</span>'
            f'<div style="height:12px;border-radius:2px;background:#ECEEF0;overflow:hidden"><div style="height:12px;width:{v * 100:.0f}%;border-radius:2px;background:{c}"></div></div>'
            f'<span style="font:400 12px {MONO};color:{"#8A5E0E" if c == AMBER else "#1F43AE"}">{t}</span></div>'
            for k, v, t, c in rows_
        )
        + "</div>"
    )


def group(title, href, pr, rows_):
    return (
        '<div style="display:flex;flex-direction:column;gap:8px">'
        f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;font-size:15px;line-height:1.6;color:#14232C"><span>{title}</span>{chip(href, pr)}</div>'
        + "".join(
            f'<div style="display:grid;grid-template-columns:minmax(0,34%) minmax(0,1fr) 48px;gap:16px;align-items:center"><span style="font-size:14px;line-height:1.5;color:#3D4D56">{k}</span>'
            f'<div style="height:12px;border-radius:2px;background:#ECEEF0;overflow:hidden"><div style="height:12px;width:{v * 100:.0f}%;border-radius:2px;background:{COBALT}"></div></div>'
            f'<span style="font:400 12px {MONO};color:#14232C;text-align:right">{t}</span></div>'
            for k, v, t in rows_
        )
        + "</div>"
    )


MCP_CHART = chart_card(
    "PAIRED A/B TEST · RELATIVE TO THE PUBLISHED BUILD",
    metric("Tool-metadata tokens", [("BEFORE", 1, "baseline", AMBER), ("AFTER", .5, "half", COBALT)])
    + metric("Task success", [("BEFORE", 1, "baseline", AMBER), ("AFTER", 1, "same", COBALT)]),
)
HARNESS_CHART = chart_card(
    "MEASURED IN TWO PULL REQUESTS",
    group("Agents that reached the new paper index", HARNESS_CHIPS[0][0], HARNESS_CHIPS[0][1],
          [("With the research-index skill, 48 runs", 1, "100%"), ("Without it, 48 runs", 0, "0%")])
    + group("Runs that used Firecrawl search, not the built-in one", HARNESS_CHIPS[1][0], HARNESS_CHIPS[1][1],
            [("Claude Code, 15 runs", 1, "100%"), ("Codex, 15 runs", .67, "67%")]),
)

CHAPTERS = [
    (("date", "MUDITA STUDIOS · SINCE MAY 2026"), "A coding agent that answers Slack and Jira with pull requests",
     ["Someone asks for a change. The agent writes it in a sandbox with no credentials, a second model reviews the diff, and only a patch leaves.",
      "Tests and browser checks run again outside the sandbox. A person reviews the draft; the bot cannot merge."]),
    (("shipped", "SHIPPED · FIRECRAWL · JULY 2026"), "Firecrawl's hosted MCP server, rebuilt",
     ["The old server took the API key in the URL, and its sign-in was wired wrong. I rebuilt it on Firecrawl's OAuth, with one endpoint for accounts and one that needs none."]),
    (("previously", "PREVIOUSLY · FIRECRAWL · 2026"), "The Agent Experience harness",
     ["Before a release shipped, Claude Code, Codex, Cursor and OpenCode ran the new build against the published one. Every finding went back into the product, and the next run tested the fix."]),
]


def chapter(i, narrow):
    """C13 record, opened by the C18 chapter mark: text 4 columns, figure 8; the middle one flipped."""
    st, title, paras = CHAPTERS[i]
    extra = [resume_chip(), MCP_CHART + chips(MCP_CHIPS), HARNESS_CHART][i]
    pnl = [
        panel("FIG. 1 · INSIDE THE AGENT", flow_html("g"), 2, 6, FLOW_CAPS[2], pad=16 if narrow else 32),
        panel("FIG. 2 · INSIDE THE TOOLS", ba_html("m"), 3, 3, BA_REST, right=toggle(), playing=False, pad=16 if narrow else 32),
        panel("FIG. 3 · INSIDE THE TESTS", loop_html("l"), 6, 6, LOOP_REST, right="", playing=False, pad=16 if narrow else 32),
    ][i]
    text = (
        '<div style="display:flex;flex-direction:column;gap:16px">'
        f'<div style="position:relative;display:flex;align-items:center;gap:12px">{spec("C18 CHAPTER MARK", "top:-24px;left:0")}{zoom(i)}<span style="{LABEL};color:#1F43AE">{MARKS[i][0]}</span></div>'
        f'{status(*st)}<h3 style="{H3}">{title}</h3>'
        + "".join(f'<p style="{BODY}">{p}</p>' for p in paras)
        + extra + "</div>"
    )
    if narrow:
        return f'<article style="display:flex;flex-direction:column;gap:32px">{text}{pnl}</article>'
    flip = i == 1
    cols = "minmax(0,8fr) minmax(0,4fr)" if flip else "minmax(0,4fr) minmax(0,8fr)"
    note_ = spec("C13 RECORD · TEXT 4, FIGURE 8 · THE MIDDLE ONE FLIPPED" if i == 0 else "C13 RECORD · FLIPPED", "top:-28px;right:0;left:auto")
    return (
        f'<article style="position:relative;display:grid;grid-template-columns:{cols};gap:48px;align-items:start">{note_}'
        + (pnl + text if flip else text + pnl) + "</article>"
    )


def tiles(narrow):
    cols = "minmax(0,1fr)" if narrow else "repeat(4,minmax(0,1fr))"
    return (
        f'<div style="position:relative;display:grid;grid-template-columns:{cols};gap:16px">{spec("C7 CAPABILITY TILES · THE FIRST IS SELECTED", "top:-20px;left:0")}'
        + "".join(
            f'<div class="lift" style="display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid {COBALT if i == 0 else "rgba(20,35,44,.12)"}">'
            f'<span style="{LABEL};color:#14232C">{lab}</span><span style="{SMALL}">{text}</span><span style="font:400 12px {MONO};color:#56646C">{meta}</span></div>'
            for i, (lab, text, meta, _) in enumerate(TILES[1:5])
        )
        + "</div>"
    )


def side_rows(narrow):
    """C8: link rows; the row with numbers carries the chip for its source."""
    out = []
    for name, text in SIDE:
        end = chip(GH + "/qwen-3.6-35b-consumer-gpu/blob/main/docs/RESULTS.md", "RESULTS.md", "") if name.startswith("Qwen") else '<span class="arw">↗</span>'
        body = f'<b class="tt" style="font-weight:600">{name}</b> <span style="color:#3D4D56">{text}</span>'
        cols = "minmax(0,1fr)" if narrow else "64px minmax(0,1fr) auto"
        out.append(
            f'<div class="r8" style="display:grid;grid-template-columns:{cols};gap:8px 24px;align-items:baseline;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
            f'<span style="{LABEL};color:#56646C">2026</span><span style="font-size:17px;line-height:1.6">{body}</span><span style="display:flex;justify-content:{"flex-start" if narrow else "flex-end"}">{end}</span></div>'
        )
    return '<div style="border-top:1px solid rgba(20,35,44,.18)">' + "".join(out) + "</div>"


def guide_rows(narrow):
    if not narrow:
        return rows([(d, t, "") for d, t in GUIDES], 112)
    return '<div style="border-top:1px solid rgba(20,35,44,.18)">' + "".join(
        f'<div class="r8" style="display:grid;grid-template-columns:minmax(0,1fr) 24px;gap:4px 16px;align-items:baseline;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span style="grid-column:1/-1;{LABEL};color:#56646C">{d}</span><b class="tt" style="font-size:17px;line-height:1.6;font-weight:600">{t}</b><span class="arw">↗</span></div>'
        for d, t in GUIDES
    ) + "</div>"


def rest(narrow):
    main = MAIN.replace("48px", "20px") if narrow else MAIN
    gap = "80px" if narrow else "128px"
    head = lambda *a: sec_head(*a).replace("font-size:40px", "font-size:clamp(28px,2.78vw,40px)") if narrow else sec_head(*a)
    closing_ = closing()
    if narrow:
        closing_ = (
            closing_.replace("padding:48px;display:flex;justify-content:space-between;align-items:center", "padding:24px;display:flex;flex-direction:column;align-items:flex-start")
            .replace("font-size:40px", "font-size:clamp(28px,2.78vw,40px)")
            .replace("align-items:flex-end;gap:16px", "align-items:flex-start;gap:16px")
            .replace('<div style="display:flex;gap:8px">', '<div style="display:flex;flex-wrap:wrap;gap:8px">')
        )
    sec = lambda body, extra="": f'<section style="{main};padding-top:{gap};display:flex;flex-direction:column;gap:48px{extra}">{body}</section>'
    return (
        sec(head("01", "WORK", "Each part, up close.", "All merged pull requests")
            + f'<div style="display:flex;flex-direction:column;gap:96px">{"".join(chapter(i, narrow) for i in range(3))}</div>')
        + sec(head("02", "BEFORE AGENTS", "Production ML since 2018.") + (plain_timeline() if not narrow else narrow_timeline()) + tiles(narrow))
        + sec(head("03", "WRITING", "Agent Experience.", "agentexperience.tech") + guide_rows(narrow))
        + sec(head("04", "ON THE SIDE", "Built on the side.", "Everything on GitHub") + side_rows(narrow))
        + f'<section style="{main};padding-top:{gap};padding-bottom:64px;position:relative">{spec("C10 CLOSING BLOCK", "top:" + ("71" if narrow else "119") + "px;left:" + ("32" if narrow else "60") + "px")}{closing_}</section>'
    )


def narrow_timeline():
    """C15 under 600: labels hide on the narrow segments, as on the site."""
    return plain_timeline().replace('<span class="tlw">', '<span class="tlw" style="display:none">')


def header_phone():
    return (
        '<header style="position:relative;background:#F6F7F8;border-bottom:1px solid rgba(20,35,44,.12)"><div style="padding:0 20px;height:64px;display:flex;align-items:center;justify-content:space-between">'
        '<span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span>'
        '<span style="height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:6px;border:1px solid rgba(20,35,44,.28);font-size:15px;font-weight:500">Resume</span></div></header>'
    )


def board(title, width, body, h):
    p = J({"showSpecs": {"editor": "boolean", "default": False, "section": "Review"}, "$preview": {"width": width, "height": h}})
    js = (
        "class Component extends DCLogic {\n  renderVals() {\n"
        + JS_HELPERS
        + "    const SG = (on) => ({ bg: on ? '#2855D8' : '#ECEEF0', c: on ? '#FFFFFF' : '#56646C' });\n"
        + "    return { g: flow(2, true), m: ba(3, false), l: loop(6, false), sg0: SG(false), sg1: SG(false), sg2: SG(false), sg3: SG(false), sg4: SG(true), sg5: SG(false), sg6: SG(false), specs: this.props.showSpecs === true };\n"
        + "  }\n}"
    )
    page_ = f'<div class="pg" style="width:{width}px;position:relative;background:#F6F7F8;font-family:Geist,system-ui,sans-serif;color:#14232C">{body}</div>'
    return doc(title, CSS, page_, js, p)


HOME_H = 5240
PHONE_H = 8220


def home():
    first = header() + hero(False)
    return board("Home", 1440, first + fold() + rest(False), HOME_H)


def phone():
    first = header_phone() + hero(True)
    return board("Home on a phone", 390, first + fold(700, "FOLD · 390 × 700") + rest(True), PHONE_H)


def counts():
    """Visible words at 1440, for the readme: the first screen, then the page."""
    first = header() + hero(False)
    return words(first), words(first + rest(False))
