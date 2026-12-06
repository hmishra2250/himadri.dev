"""10 Rethink and options A to C: three directions for Home, built from the v3 parts.

Each option board is a static frame of the page (figures paused on one step),
under an annotation band that says what the option fixes and what it costs.
"""
from common import *
from home import status, TILES, timeline, row_link, PR, GH
from system import BOARD, KICK, SUB, NOTE, BH1, LEAD, CARD, props

MAIN = "max-width:1200px;margin:0 auto;padding:0 48px"
H1 = "margin:0;font-size:56px;line-height:1.02;letter-spacing:-.04em;font-weight:600"
H2 = "margin:0;font-size:40px;line-height:1.08;letter-spacing:-.03em;font-weight:600"
H3 = "margin:0;font-size:24px;line-height:1.25;letter-spacing:-.02em;font-weight:600"
TITLE = "font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600"
BODY = "margin:0;font-size:17px;line-height:1.6;color:#3D4D56"
SMALL = "margin:0;font-size:15px;line-height:1.6;color:#3D4D56"
PORTRAIT = "/_blob/2e70a4fc5c7a4072d5dafbc2f9396814"
SPEC = "#C2185B"

NAME = "Himadri Mishra"
ROLE = "AI ENGINEER, 8+ YEARS · REMOTE, INDIA"
STATEMENT = "I build agents, and the MCP servers, CLIs and SDKs they run on."
LEAD_TEXT = "I build AI products at Mudita Studios and write Agent Experience, a guide to how agents use software. Before that, Firecrawl (YC S22); before agents, production ML since 2018."
PROOF = 'Last shipped: Firecrawl\'s hosted MCP server, rebuilt so agents load half the tool-metadata tokens with no drop in task success, in a <span class="tl">paired A/B test ↗</span>.'

WORK = [
    ("01 · MUDITA STUDIOS", ("date", "SINCE MAY 2026"), "A coding agent for Slack and Jira", "A ticket in, a draft pull request out."),
    ("02 · FIRECRAWL", ("shipped", "SHIPPED"), "The hosted MCP server, rebuilt", "Sign-in that works, half the tokens."),
    ("03 · FIRECRAWL", ("previously", "PREVIOUSLY"), "The Agent Experience harness", "Real agents test every release."),
]
MCP_CHIPS = [(PR + "308", "firecrawl-mcp-server #308"), (PR + "332", "firecrawl-mcp-server #332"), (PR + "363", "firecrawl-mcp-server #363"), ("https://github.com/firecrawl/firecrawl-docs/pull/1158", "firecrawl-docs #1158")]
HARNESS_CHIPS = [(PR + "340", "firecrawl-mcp-server #340")]


# ---------------------------------------------------------------- shared pieces


def fold(y=790, label="FOLD · 1440 × 790"):
    return (
        f'<div aria-hidden="true" style="position:absolute;left:0;right:0;top:{y}px;z-index:30;display:flex;align-items:center;gap:12px;{MICRO};color:{SPEC};pointer-events:none">'
        f'<span style="flex:1;border-top:1px dashed {SPEC}"></span>{label}<span style="width:48px;border-top:1px dashed {SPEC}"></span></div>'
    )


def note(text, style=""):
    return f'<span class="spec" style="{style}">{text}</span>'


def band(letter, name, idea, fixes, cost):
    col = lambda head, items: (
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:{SPEC}">{head}</span>'
        + "".join(f'<p style="{SMALL};color:#14232C">{t}</p>' for t in items) + "</div>"
    )
    return (
        f'<div style="background:#ECEEF0;border-bottom:2px dashed {SPEC};padding:48px 120px;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:{SPEC}">OPTION {letter} · A DIRECTION FOR HOME</span>'
        f'<h1 style="{H2}">{name}</h1><p style="{BODY}">{idea}</p></div>'
        f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px">{col("WHAT IT FIXES", fixes)}{col("WHAT IT COSTS", cost)}</div>'
        "</div>"
    )


def header(ink=False):
    bg, line, fg, mute, pill = ("#0E1A21", "#2B3D47", "#E6ECEF", "#8FA1AB", "#16252E") if ink else ("#F6F7F8", "rgba(20,35,44,.12)", "#14232C", "#56646C", "#ECEEF0")
    mark_bg, mark_fg = ("#E6ECEF", "#0E1A21") if ink else ("#14232C", "#FFFFFF")
    anchors = "".join(
        f'<span style="height:44px;display:inline-flex;align-items:center;padding:0 12px;border-radius:6px;font-size:15px;color:{fg if i == 0 else mute};background:{pill if i == 0 else "transparent"}">{a}</span>'
        for i, a in enumerate(["Work", "Background", "Writing"])
    )
    return (
        f'<header style="background:{bg};border-bottom:1px solid {line}"><div style="{MAIN};height:64px;display:flex;align-items:center;justify-content:space-between">'
        f'<div style="display:flex;align-items:center;gap:24px"><span style="width:32px;height:32px;border-radius:6px;background:{mark_bg};color:{mark_fg};display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span>'
        f'<nav style="display:flex;gap:4px">{anchors}</nav></div>'
        f'<span style="height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:6px;border:1px solid {line if ink else "rgba(20,35,44,.28)"};font-size:15px;font-weight:500;color:{fg}">Resume</span></div></header>'
    )


def identity(ink=False):
    fg, mute = ("#E6ECEF", "#8FA1AB") if ink else ("#14232C", "#56646C")
    return (
        f'<div style="display:flex;align-items:center;gap:12px"><img src="{PORTRAIT}" alt="{NAME}" style="width:48px;height:48px;border-radius:12px;object-fit:cover">'
        f'<div style="display:flex;flex-direction:column;gap:2px"><b style="font-size:15px;font-weight:600;color:{fg}">{NAME}</b><span style="{LABEL};color:{mute}">{ROLE}</span></div></div>'
    )


def button(text, bright=False):
    bg, fg = ("#9DB6FF", "#0E1A21") if bright else ("#2855D8", "#FFFFFF")
    return f'<span class="btn" style="align-self:flex-start;height:48px;display:inline-flex;align-items:center;gap:8px;padding:0 24px;border-radius:6px;background:{bg};color:{fg};font-size:15px;font-weight:500">{text}</span>'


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
    return f'<span style="height:44px;min-width:{w}px;padding:0 16px;display:inline-flex;align-items:center;justify-content:center;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font-size:14px;font-weight:500">{text}</span>'


def controls(k, n, playing=False):
    return (
        '<div style="display:flex;align-items:center;gap:16px;border-top:1px solid #2B3D47;padding-top:16px">'
        f'<div style="display:flex;gap:8px">{ctl("Pause" if playing else "Play")}{ctl("←", 44)}{ctl("→", 44)}</div>'
        f'<div style="flex:1">{bars(k, n)}</div></div>'
    )


def panel(label, form, k, n, caption=None, right=None, playing=True, pad=32, extra=""):
    """An ink figure panel paused on step k, with its controls and caption."""
    cap = ""
    if caption:
        step = "AT REST · EVERY STEP SHOWN" if k >= n else f"STEP {k + 1} OF {n}"
        cap = f'<p style="margin:0;font-size:17px;line-height:1.6;color:#E6ECEF"><span style="{MICRO};color:#8FA1AB;display:block;margin-bottom:4px">{step}</span>{caption}</p>'
    return (
        f'<div class="ink" style="position:relative;background:#0E1A21;border-radius:12px;padding:{pad}px;display:flex;flex-direction:column;gap:24px;color:#E6ECEF;{extra}">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;gap:16px;{LABEL};color:#8FA1AB"><span>{label}</span>{right if right is not None else live()}</div>'
        f'<div class="fig">{form}</div>' + controls(k, n, playing) + cap + "</div>"
    )


def mini_bars(rows):
    """Two or three thin bars for a result: (key, value 0..1, text, colour)."""
    return (
        '<div style="display:flex;flex-direction:column;gap:6px">'
        + "".join(
            '<div style="display:grid;grid-template-columns:64px minmax(0,1fr) 64px;gap:12px;align-items:center">'
            f'<span style="{MICRO};color:#56646C">{key}</span>'
            f'<div style="height:8px;border-radius:2px;background:#ECEEF0;overflow:hidden"><div style="height:8px;width:{v * 100:.0f}%;border-radius:2px;background:{c}"></div></div>'
            f'<span style="font:400 12px {MONO};color:{"#8A5E0E" if c == "#D9A55B" else "#1F43AE" if c == "#2855D8" else "#56646C"}">{t}</span></div>'
            for key, v, t, c in rows
        )
        + "</div>"
    )


def sec_head(index, label, title, link=None):
    ln = f'<span style="{LABEL};color:#56646C">{link} ↗</span>' if link else ""
    return (
        '<div style="display:flex;flex-direction:column;gap:12px">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;min-height:44px;{LABEL}"><span style="color:#1F43AE">{index} · {label}</span>{ln}</div>'
        f'<h2 style="{H2}">{title}</h2></div>'
    )


def tiles_static(lit=0, cols=3):
    out = []
    for i, (lab, text, meta, _) in enumerate(TILES):
        b = "#2855D8" if i == lit else "rgba(20,35,44,.12)"
        out.append(
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid {b}">'
            f'<span style="{LABEL};color:#14232C">{lab}</span><span style="{SMALL}">{text}</span><span style="font:400 12px {MONO};color:#56646C">{meta}</span></div>'
        )
    return f'<div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:16px">' + "".join(out) + "</div>"


def closing():
    links = "".join(
        f'<span style="height:44px;display:inline-flex;align-items:center;padding:0 12px;border-radius:6px;border:1px solid #2B3D47;color:#E6ECEF;font-size:14px">{t} ↗</span>'
        for t in ["Agent Experience", "GitHub", "LinkedIn", "X"]
    )
    return (
        f'<section style="{MAIN};padding-top:96px;padding-bottom:64px"><div class="ink" style="background:#0E1A21;border-radius:12px;padding:48px;display:flex;justify-content:space-between;align-items:center;gap:32px;color:#E6ECEF">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#8FA1AB">THE FULL RECORD</span><h2 style="{H2};color:#E6ECEF">Resume, and where I write.</h2></div>'
        f'<div style="display:flex;flex-direction:column;align-items:flex-end;gap:16px">{button("Read the resume →", True)}<div style="display:flex;gap:8px">{links}</div></div>'
        "</div></section>"
    )


def page(body):
    return f'<div class="pg" style="width:1440px;position:relative;background:#F6F7F8">{body}</div>'


CSS_OPT = (
    ".spec{position:absolute;z-index:5;padding:2px 6px;border-radius:4px;background:#C2185B;color:#fff;"
    + MICRO
    + ";white-space:nowrap;pointer-events:none}.spread>div{flex-direction:row!important;gap:0!important}.spread>div>div{flex:1;padding:0 24px}"
    ".spread>div>div:first-child{padding-left:0;border-right:1px solid #2B3D47}.big .ff{--g:64px;--r:72px}.big .nd{min-height:72px;padding:16px}.big .nd b{font-size:17px}"
)
CSS = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_CHIP, CSS_CTL] + FIG_CSS + [CSS_BAR, CSS_OPT]


def js(vals):
    return (
        "class Component extends DCLogic {\n  renderVals() {\n"
        + JS_HELPERS
        + "    const SG = (on) => ({ bg: on ? '#2855D8' : '#ECEEF0', c: on ? '#FFFFFF' : '#56646C' });\n"
        + f"    return {{ {vals} }};\n  }}\n}}"
    )


SG_VALS = "sg0: SG(false), sg1: SG(false), sg2: SG(false), sg3: SG(false), sg4: SG(false), sg5: SG(true), sg6: SG(true), specs: false"
CH_VALS = "c2: { b1: 1, a1: 0.5, b2: 1, a2: 1, bo: 1, ao: 1 }, c3: { r1: 1, r2: 0, r3: 1, r4: 0.67 }"


# ======================================================================= Option A · One stage


def option_a():
    tabs = "".join(
        f'<div style="position:relative;overflow:hidden;display:flex;flex-direction:column;gap:8px;padding:20px 24px;border-radius:12px;background:{"#16254A" if i == 0 else "#16252E"};border:1px solid {"#4C7DFF" if i == 0 else "#2B3D47"}">'
        + (f'<span style="position:absolute;left:0;top:0;height:2px;width:{3 / 7 * 100:.0f}%;background:#4C7DFF"></span>' if i == 0 else "")
        + f'<span style="display:flex;justify-content:space-between;{LABEL};color:#8FA1AB"><span>{lab}</span><span>{st[1]}</span></span>'
        f'<b style="{TITLE};color:#FFFFFF">{t}</b><span style="font-size:15px;line-height:1.6;color:#C9D3D8">{line} →</span></div>'
        for i, (lab, st, t, line) in enumerate(WORK)
    )
    stage = (
        f'<section class="ink" style="background:#0E1A21;color:#E6ECEF;padding:32px 0"><div style="{MAIN};display:flex;flex-direction:column;gap:32px">'
        '<div style="display:grid;grid-template-columns:minmax(0,6fr) minmax(0,6fr);gap:48px;align-items:center">'
        f'<div style="display:flex;flex-direction:column;gap:16px">{identity(True)}<h1 style="{H1};font-size:48px;color:#FFFFFF">{STATEMENT}</h1>'
        f'<p style="margin:0;font-size:17px;line-height:1.6;color:#C9D3D8">{LEAD_TEXT}</p>'
        f'<p style="margin:0;font-size:15px;line-height:1.6;color:#8FA1AB">{PROOF}</p>{button("See what each one changed ↓", True)}</div>'
        '<div style="display:flex;flex-direction:column;gap:20px">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;{LABEL};color:#8FA1AB"><span>FIG. 0 · 01 · THE CODING AGENT</span><span style="display:flex;align-items:center;gap:16px">{live()}{ctl("Pause")}</span></div>'
        f'<div class="fig">{flow_html("g")}</div>{bars(2, 6)}'
        f'<p style="margin:0;font-size:17px;line-height:1.6;color:#E6ECEF"><span style="{MICRO};color:#8FA1AB;display:block;margin-bottom:4px">STEP 3 OF 6</span>A second model that did not write the code reviews the diff.</p></div>'
        "</div>"
        f'<nav style="position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{note("C12 ON INK · THE CARDS ARE THE STAGE TABS", "top:-12px;left:12px")}{tabs}</nav>'
        "</div></section>"
    )
    sheet = lambda st, title, visual, text, ch: (
        f'<article style="display:flex;flex-direction:column;gap:16px;padding:24px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">'
        f'{st}<h3 style="{TITLE};margin:0">{title}</h3>{visual}<p style="{SMALL}">{text}</p>{ch}'
        f'<span style="margin-top:auto;font-size:14px;font-weight:500;color:#1F43AE">Step through it in the stage ↑</span></article>'
    )
    guard = (
        '<div style="display:flex;flex-direction:column">'
        + "".join(
            f'<div style="display:grid;grid-template-columns:24px minmax(0,1fr);gap:8px;padding:8px 0;border-top:1px solid rgba(20,35,44,.12)"><span style="font:400 12px {MONO};color:#1F43AE">{n}</span><span style="font-size:15px;line-height:1.5">{t}</span></div>'
            for n, t in [("01", "No keys in the sandbox."), ("02", "A second model reviews the diff."), ("03", "Only a patch leaves."), ("04", "Checks it cannot touch."), ("05", "The bot cannot merge.")]
        )
        + "</div>"
    )
    sheets = (
        '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;align-items:stretch">'
        + sheet(status("date", "MUDITA STUDIOS · SINCE MAY 2026"), "A coding agent that answers Slack and Jira with pull requests", guard,
                "Someone asks in Slack or Jira; a person reviews a draft pull request that has already passed checks the agent could not touch.", resume_chip())
        + sheet(status("shipped", "SHIPPED · FIRECRAWL · JULY 2026"), "Firecrawl's hosted MCP server, rebuilt",
                mini_bars([("TOKENS", 1, "baseline", "#D9A55B"), ("", .5, "half", "#2855D8"), ("SUCCESS", 1, "baseline", "#D9A55B"), ("", 1, "same", "#2855D8")]),
                "Sign-in moved to Firecrawl OAuth, with a keyless endpoint so an agent can start without an account. Claude and Codex connectors run on it.", chips(MCP_CHIPS[:2]))
        + sheet(status("previously", "PREVIOUSLY · FIRECRAWL · MAY TO SEPTEMBER 2026"), "The Agent Experience harness",
                mini_bars([("SKILL", 1, "100%", "#2855D8"), ("NONE", 0, "0%", "#2855D8"), ("CLAUDE", 1, "100%", "#2855D8"), ("CODEX", .67, "67%", "#2855D8")]),
                "Real coding agents ran each candidate build against the published one, in a paired A/B test, and every finding went back into the product.", chips(HARNESS_CHIPS))
        + "</div>"
    )
    body = (
        header(True) + stage + fold()
        + f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:40px;position:relative">'
        + note("THREE EVIDENCE SHEETS · NO SECOND FIGURE", "top:72px;right:48px")
        + sec_head("01", "SELECTED WORK", "What each one changed.", "All merged pull requests") + sheets + "</section>"
        + f'<section style="{MAIN};padding-top:112px;display:flex;flex-direction:column;gap:40px">'
        + sec_head("02", "BACKGROUND", "Production ML since 2018, before agents.") + timeline() + tiles_static() + "</section>"
        + f'<section style="{MAIN};padding-top:64px"><p style="{NOTE}">03 Writing and 04 On the side follow as on board 06.</p></section>'
        + closing()
    )
    board = band(
        "A", "One stage.",
        "The first screen is one ink stage: the statement on the left, the live figure on the right, and the three systems as tabs along its foot. Below, the page turns to pearl and each system gets an evidence sheet. Every diagram lives in the stage, once.",
        ["The coding agent no longer appears twice.", "The page below the stage is short and even: three sheets in a row, no empty columns.", "The strongest first impression of the three: the work is running before anyone scrolls."],
        ["Two of the three diagrams sit behind tabs; a reader of the MCP sheet must go back up to see its figure.", "A dark first screen is a larger change from the pearl site.", "Stories shrink to two sentences a system."],
    ) + page(body)
    return doc("Option A: One stage", CSS, f'<div style="width:1440px;font-family:Geist,system-ui,sans-serif;color:#14232C">{board}</div>', js(f"g: flow(2, true), {SG_VALS}, {CH_VALS}"), props(1440, 3300))


# ======================================================================= Option B · Three chapters


def option_b():
    pipeline = (
        '<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px">'
        + "".join(
            f'<div style="display:flex;flex-direction:column;gap:6px"><span style="height:6px;border-radius:2px;background:{"#2855D8" if i == 2 else "#14232C" if i < 2 else "#ECEEF0"}"></span>'
            f'<span style="{MICRO};color:{"#1F43AE" if i == 2 else "#56646C"};white-space:nowrap">{t}</span></div>'
            for i, t in enumerate(["ASK", "AGENT", "REVIEW", "CHECKS", "DRAFT", "PERSON"])
        )
        + "</div>"
    )
    visuals = [
        pipeline,
        mini_bars([("BEFORE", 1, "baseline", "#D9A55B"), ("AFTER", .5, "half", "#2855D8")]),
        mini_bars([("SKILL", 1, "100%", "#2855D8"), ("NONE", 0, "0%", "#2855D8")]),
    ]
    vlabel = ["SIX STEPS, CHECKED OUTSIDE THE SANDBOX", "TOOL-METADATA TOKENS, PAIRED A/B TEST", "AGENTS THAT REACHED THE PAPER INDEX, 48 RUNS"]
    cards = "".join(
        f'<div style="position:relative;overflow:hidden;display:flex;flex-direction:column;gap:10px;padding:20px 24px;border-radius:12px;background:#fff;border:1px solid {"#2855D8" if i == 0 else "rgba(20,35,44,.12)"}">'
        + (f'<span style="position:absolute;left:0;top:0;height:2px;width:43%;background:#2855D8"></span>' if i == 0 else "")
        + f'<span style="display:flex;justify-content:space-between;{LABEL};color:#56646C"><span>{lab}</span>{status(*st)}</span>'
        f'<b style="{TITLE}">{t} <span class="arw">→</span></b>'
        f'<span style="{MICRO};color:#56646C">{vlabel[i]}</span>{visuals[i]}</div>'
        for i, (lab, st, t, line) in enumerate(WORK)
    )
    hero = (
        f'<section style="{MAIN};padding-top:40px"><div style="position:relative;display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:center">'
        f'<div style="display:flex;flex-direction:column;gap:20px">{identity()}<h1 style="{H1}">{STATEMENT}</h1>'
        f'<p style="margin:0;font-size:21px;line-height:1.5;color:#3D4D56">{LEAD_TEXT}</p><p style="{SMALL}">{PROOF}</p>{button("See the three systems ↓")}</div>'
        f'<nav style="position:relative;display:flex;flex-direction:column;gap:12px">{note("C12 WITH A PROOF GLYPH · THE PEAK WAITS BELOW", "top:-24px;left:0")}{cards}</nav>'
        "</div></section>"
    )
    lede = lambda st, title, text: (
        '<div style="display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:end">'
        f'<div style="display:flex;flex-direction:column;gap:12px">{st}<h3 style="{H3};font-size:32px;letter-spacing:-.03em">{title}</h3></div>'
        f'<p style="{BODY}">{text}</p></div>'
    )
    steps = (
        '<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:24px">'
        + "".join(
            f'<div style="display:flex;flex-direction:column;gap:8px;padding-top:12px;border-top:2px solid {"#2855D8" if i == 2 else "#14232C" if i < 2 else "rgba(20,35,44,.18)"}">'
            f'<span style="font:500 12px {MONO};color:{"#1F43AE" if i == 2 else "#56646C"}">0{i + 1}</span>'
            f'<span style="font-size:15px;line-height:1.5;color:{"#14232C" if i <= 2 else "#56646C"}">{c}</span></div>'
            for i, c in enumerate(FLOW_CAPS)
        )
        + "</div>"
    )
    ch1 = (
        '<article style="position:relative;display:flex;flex-direction:column;gap:32px">'
        + note("CHAPTER 1 · FLOW FORM, FULL WIDTH · THE STEPS ARE THE STORY", "top:-24px;left:0")
        + lede(status("date", "MUDITA STUDIOS · SINCE MAY 2026"), "A coding agent that answers Slack and Jira requests with pull requests",
               "Someone asks for a change. A person gets back a draft pull request that has already passed checks the agent could not touch, and the bot cannot merge it.")
        + panel("FIG. 1 · INSIDE THE CODING AGENT", f'<div class="big">{flow_html("g")}</div>', 2, 6, None, pad=40)
        + steps + resume_chip() + "</article>"
    )
    head2 = (
        '<div style="display:flex;align-items:center;gap:16px">'
        '<div role="radiogroup" style="position:relative;display:flex;padding:4px;border-radius:8px;background:#16252E;border:1px solid #2B3D47">'
        '<span style="position:absolute;top:4px;bottom:4px;left:50%;width:calc(50% - 4px);border-radius:6px;background:#2B3D47"></span>'
        '<span style="position:relative;height:36px;width:80px;display:flex;align-items:center;justify-content:center;font-size:14px;color:#8FA1AB">Before</span>'
        '<span style="position:relative;height:36px;width:80px;display:flex;align-items:center;justify-content:center;font-size:14px;color:#FFFFFF">After</span></div></div>'
    )
    ch2 = (
        '<article style="position:relative;display:flex;flex-direction:column;gap:32px">'
        + note("CHAPTER 2 · BEFORE AND AFTER AS A SPREAD · THE CHART SITS WITH THE CLAIM", "top:-24px;left:0")
        + lede(status("shipped", "SHIPPED · FIRECRAWL · JULY 2026"), "Firecrawl's hosted MCP server, rebuilt",
               "The old server took the API key in the URL, and its OAuth flow was wired wrong, so sign-in failed a lot. I rebuilt it on Firecrawl's OAuth with two endpoints: one for accounts and one that needs none.")
        + panel("FIG. 2 · THE HOSTED MCP SERVER", f'<div class="spread">{ba_html("m")}</div>', 3, 3, None, right=head2, playing=False, pad=40)
        + '<div style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:center">'
        + chart_mcp("o", "c2")
        + f'<div style="display:flex;flex-direction:column;gap:16px"><p style="{BODY}">Agents now load half the tool-metadata tokens, and task success stayed the same in a paired A/B test. Firecrawl\'s Claude and Codex connectors run on it.</p>{chips(MCP_CHIPS)}</div>'
        + "</div></article>"
    )
    ch3 = (
        '<article style="position:relative;display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:start">'
        + note("CHAPTER 3 · LOOP FORM, MIRRORED · MEASURES UNDER THE TEXT", "top:-24px;left:0")
        + panel("FIG. 3 · INSIDE THE HARNESS", loop_html("l"), 6, 6, LOOP_REST, right="", playing=False)
        + '<div style="display:flex;flex-direction:column;gap:20px">'
        + f'{status("previously", "PREVIOUSLY · FIRECRAWL · MAY TO SEPTEMBER 2026")}<h3 style="{H3};font-size:32px;letter-spacing:-.03em">The Agent Experience harness</h3>'
        + f'<p style="{BODY}">Before a release shipped, real coding agents (Claude Code, Codex, Cursor, OpenCode) ran the candidate build against the published one. Every quote in a weekly report was checked against its run, and the next run tested each fix.</p>'
        + chart_two_prs("o", "c3") + chips(HARNESS_CHIPS) + "</div></article>"
    )
    body = (
        header() + hero + fold()
        + f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:96px">'
        + sec_head("01", "SELECTED WORK", "Three systems, each shown running.", "All merged pull requests") + ch1 + ch2 + ch3 + "</section>"
        + f'<section style="{MAIN};padding-top:128px;display:flex;flex-direction:column;gap:40px">'
        + sec_head("02", "BACKGROUND", "Production ML since 2018, before agents.") + timeline() + tiles_static() + "</section>"
        + f'<section style="{MAIN};padding-top:64px"><p style="{NOTE}">03 Writing and 04 On the side follow as on board 06.</p></section>'
        + closing()
    )
    board = band(
        "B", "Three chapters.",
        "A light first screen: the statement, and the three systems as cards that each carry their proof (the six steps, the token bars, the 100% and 0%). Below, each system becomes a chapter shaped by its own diagram: the coding agent at full width with its steps as the story, the MCP server as a before and after spread, the harness mirrored with its measures.",
        ["No figure repeats: the hero shows results, the chapters show how.", "Three different shapes, so the blocks no longer weigh the same.", "Text, figure and chart line up; no empty columns.", "Proof is in the first screen as well as in depth."],
        ["The first five seconds are calmer: no dark figure moves until the reader scrolls.", "The longest page of the three.", "Three layouts to build and keep, not one."],
    ) + page(body)
    return doc("Option B: Three chapters", CSS, f'<div style="width:1440px;font-family:Geist,system-ui,sans-serif;color:#14232C">{board}</div>', js(f"g: flow(2, true), m: ba(3, false), l: loop(6, false), {SG_VALS}, {CH_VALS}"), props(1440, 4700))


# ======================================================================= Option C · The overview


def option_c():
    tabs = "".join(
        f'<span style="height:32px;padding:0 12px;display:inline-flex;align-items:center;border-radius:6px;font-size:14px;color:{"#FFFFFF" if i == 0 else "#8FA1AB"};background:{"#2B3D47" if i == 0 else "transparent"}">{t}</span>'
        for i, t in enumerate(["01 Coding agent", "02 MCP server", "03 Harness"])
    )
    fig = (
        '<div class="ink" style="grid-column:8/13;grid-row:1;background:#0E1A21;border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:16px;color:#E6ECEF">'
        f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;padding:4px;border-radius:8px;border:1px solid #2B3D47">{tabs}</div>{live("")}</div>'
        f'<div class="fig">{flow_html("g")}</div>{bars(2, 6)}<p style="margin:0;font-size:15px;line-height:1.6">A second model reviews the diff.</p></div>'
    )
    tile = lambda kick, title, inner, foot, ink=False: (
        f'<div style="grid-column:span 3;display:flex;flex-direction:column;gap:12px;padding:20px;border-radius:12px;'
        + ("background:#0E1A21;color:#E6ECEF" if ink else "background:#fff;border:1px solid rgba(20,35,44,.12)")
        + f'"><span style="{MICRO};color:{"#8FA1AB" if ink else "#56646C"}">{kick}</span><b style="font-size:15px;line-height:1.4;font-weight:600">{title}</b>{inner}'
        f'<span style="margin-top:auto;font-size:14px;font-weight:500;color:{"#9DB6FF" if ink else "#1F43AE"}">{foot}</span></div>'
    )
    mini_tl = (
        '<div style="position:relative;height:20px">'
        + "".join(
            f'<span style="position:absolute;top:0;bottom:0;left:{l}%;width:{w}%;border-radius:2px;background:{c}"></span>'
            for l, w, c in [(3.6, 35.3, "#ECEEF0"), (39.4, 8.2, "#D7DCE0"), (47.7, 24.5, "#ECEEF0"), (72.4, 8.9, "#D7DCE0"), (88.1, 7, "#ECEEF0"), (95.3, 4.2, "#2855D8")]
        )
        + f'</div><div style="display:flex;justify-content:space-between;font:400 11px {MONO};color:#56646C"><span>2013</span><span>2018</span><span>NOW</span></div>'
    )
    grid = (
        f'<section style="{MAIN};padding-top:32px"><div style="position:relative;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:16px">'
        + note("BENTO · THE WHOLE RECORD IN THE FIRST SCREEN", "top:-24px;left:0")
        + f'<div style="grid-column:1/8;grid-row:1;display:flex;flex-direction:column;justify-content:center;gap:20px;padding-right:24px">{identity()}<h1 style="{H1};font-size:48px">{STATEMENT}</h1>'
        f'<p style="{BODY}">{LEAD_TEXT}</p><div style="display:flex;gap:16px;align-items:center">{button("See the three systems ↓")}<span style="font-size:15px;font-weight:500;color:#1F43AE">Read the resume →</span></div></div>'
        + fig
        + tile("PAIRED A/B TEST · FIRECRAWL", "Half the tool-metadata tokens, same task success.", mini_bars([("BEFORE", 1, "baseline", "#D9A55B"), ("AFTER", .5, "half", "#2855D8")]), "The hosted MCP server ↓")
        + tile("48 RUNS EACH · FIRECRAWL", "Every run with the skill reached the paper index; none without.", mini_bars([("SKILL", 1, "100%", "#2855D8"), ("NONE", 0, "0%", "#2855D8")]), "The harness ↓")
        + tile("SINCE 2018", "Production ML in vision and search, then agents.", mini_tl, "Background ↓")
        + tile("LATEST GUIDE · 12 OCT 2026", "What does an AX engineer do?", f'<p style="margin:0;font-size:14px;line-height:1.5;color:#C9D3D8">From Agent Experience, my guide to how agents use software.</p>', "agentexperience.tech ↗", True)
        + "</div></section>"
    )
    rec = lambda fig_html, text_html, flip: (
        '<article style="display:grid;grid-template-columns:'
        + ("minmax(0,5fr) minmax(0,7fr)" if flip else "minmax(0,7fr) minmax(0,5fr)")
        + ';gap:48px;align-items:start">'
        + (text_html + fig_html if flip else fig_html + text_html)
        + "</article>"
    )
    t1 = (
        f'<div style="display:flex;flex-direction:column;gap:16px">{status("date", "MUDITA STUDIOS · SINCE MAY 2026")}<h3 style="{H3}">A coding agent that answers Slack and Jira requests with pull requests</h3>'
        f'<p style="{BODY}">Someone asks for a change in Slack or Jira. The agent works in a fresh sandbox with no credentials, a second model reviews the diff, and only a patch leaves.</p>'
        f'<p style="{BODY}">The project\'s tests run again outside the sandbox, pages load in a real browser, and the bot cannot merge.</p>{resume_chip()}</div>'
    )
    t2 = (
        f'<div style="display:flex;flex-direction:column;gap:16px">{status("shipped", "SHIPPED · FIRECRAWL · JULY 2026")}<h3 style="{H3}">Firecrawl\'s hosted MCP server, rebuilt</h3>'
        f'<p style="{BODY}">The old server took the API key in the URL, and its OAuth flow was wired wrong. I rebuilt it on Firecrawl\'s OAuth with an account endpoint and a keyless one.</p>'
        + chart_mcp("o", "c2") + chips(MCP_CHIPS) + "</div>"
    )
    body = (
        header() + grid + fold()
        + f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:80px;position:relative">'
        + sec_head("01", "SELECTED WORK", "Three systems, each shown running.", "All merged pull requests")
        + rec(panel("FIG. 1 · INSIDE THE CODING AGENT", flow_html("r"), 6, 6, FLOW_REST, right="", playing=False), t1, False)
        + rec(panel("FIG. 2 · THE HOSTED MCP SERVER", ba_html("m"), 3, 3, BA_REST, right="", playing=False), t2, True)
        + f'<p style="{NOTE}">Record 3, the harness, mirrors record 1, with its measures under the text. Records alternate sides; charts sit in the text column, so no column runs empty.</p>'
        + "</section>"
        + f'<section style="{MAIN};padding-top:112px;display:flex;flex-direction:column;gap:40px">'
        + sec_head("02", "BACKGROUND", "Production ML since 2018, before agents.") + timeline() + tiles_static() + "</section>"
        + closing()
    )
    board = band(
        "C", "The overview.",
        "The first screen is a grid of tiles of different sizes: the statement, the live figure, the token result, the paper-index result, the years since 2018 and the latest guide. Each tile opens its section below, where the records alternate sides and carry their charts in the text column.",
        ["A visitor who stays 30 seconds sees the whole record: the work, the numbers, the years and the writing.", "The background is no longer buried at the bottom.", "Alternating records and charts in the text column remove the empty columns."],
        ["The busiest first screen: six things compete for the eye, against the one-action rule.", "Numbers in the first screen must stay at body size, so the tiles read as text, not dashboards.", "Closest to a common template look."],
    ) + page(body)
    return doc("Option C: The overview", CSS, f'<div style="width:1440px;font-family:Geist,system-ui,sans-serif;color:#14232C">{board}</div>', js(f"g: flow(2, true), r: flow(6, false), m: ba(3, false), {SG_VALS}, {CH_VALS}"), props(1440, 3700))


# ======================================================================= 10 Rethink


def rethink():
    diag = [
        ("The same figure twice.", "FIG. 0 in the hero and FIG. 1 just below it both show the coding agent, one scroll apart, in the same ink panel."),
        ("Every block weighs the same.", "Three records share one split: text, black panel, text, black panel, text, black panel. Board 00 names this as v2's first fault."),
        ("Empty columns.", "In records 2 and 3 the text ends hundreds of pixels before the figure and chart beside it."),
        ("Proof sits apart from the claim.", "Each chart hangs under its figure, away from the sentence it backs."),
        ("Colour lives only in the panels.", "On pearl the page is grey text and hairlines; cobalt shows up in one button and the links."),
        ("The background is the flattest part.", "Grey bars and six text cards carry eight years of work."),
    ]
    dlist = "".join(
        f'<div style="display:grid;grid-template-columns:40px 280px minmax(0,1fr);gap:16px;padding:16px 0;border-top:1px solid rgba(20,35,44,.18)">'
        f'<span style="font:400 12px {MONO};color:#1F43AE">0{i + 1}</span><b style="font-size:17px;font-weight:600">{h}</b><span style="{BODY}">{t}</span></div>'
        for i, (h, t) in enumerate(diag)
    )
    rows = [
        ("Idea", "One ink stage holds the work; evidence sheets below.", "Each system is a chapter shaped by its diagram.", "The whole record as tiles in the first screen."),
        ("First screen", "Dark. Statement, live figure, three tabs.", "Light. Statement and three cards with proof glyphs.", "Light. Six tiles, one of them the live figure."),
        ("Figures", "One, in the stage, switched by tabs.", "Three, each in its own layout; none repeats.", "A small one in the grid, then one per record."),
        ("Page length", "Shortest.", "Longest.", "Medium."),
        ("Fixes", "01, 02, 03, 04", "01, 02, 03, 04, 05", "02, 03, 04, 06"),
        ("Main risk", "Two diagrams hidden behind tabs.", "Calmer first five seconds.", "Busy first screen, template look."),
    ]
    table = (
        '<div style="display:grid;grid-template-columns:200px repeat(3,minmax(0,1fr));gap:0 24px">'
        + "".join(f'<span style="{MICRO};color:#56646C;padding:12px 0;border-bottom:1px solid rgba(20,35,44,.28)">{h}</span>' for h in ["", "A · ONE STAGE", "B · THREE CHAPTERS (RECOMMENDED)", "C · THE OVERVIEW"])
        + "".join(
            f'<b style="font-size:15px;font-weight:600;padding:16px 0;border-bottom:1px solid rgba(20,35,44,.18)">{r[0]}</b>'
            + "".join(f'<span style="{SMALL};padding:16px 0;border-bottom:1px solid rgba(20,35,44,.18);{"color:#14232C" if j == 1 else ""}">{c}</span>' for j, c in enumerate(r[1:]))
            for r in rows
        )
        + "</div>"
    )
    keep = "".join(
        f'<li style="{BODY}">{t}</li>'
        for t in [
            "Tokens, components C1 to C16, the three diagram forms and the play model stay. Each option adds only a few pieces built from them: A's evidence sheets, B's proof glyphs and step rail, C's tiles.",
            "Content and proof rules stay: every number with its pull request or resume line, no em dashes, no contractions, the homepage under 1,200 words.",
            "The first screen fits 1440 by 790 in all three.",
        ]
    )
    body = (
        f'<div class="pg" style="{BOARD};gap:72px">'
        f'<div style="display:flex;flex-direction:column;gap:16px;max-width:920px"><div style="{KICK}">10 · RETHINK · 6 DEC 2026</div>'
        f'<h1 style="{BH1}">The site matches board 06. Board 06 is the problem.</h1>'
        f'<p style="{LEAD}">The live site is a near line-for-line build of the Home board, so the gap is not in the build. The Home board uses the system\'s parts, but arranges them in ways the system itself warns against. Six faults, then three directions.</p></div>'
        f'<div style="display:flex;flex-direction:column;gap:16px"><div style="{SUB}">WHAT IS WRONG WITH HOME TODAY</div><div style="border-bottom:1px solid rgba(20,35,44,.18)">{dlist}</div></div>'
        f'<div style="display:flex;flex-direction:column;gap:16px"><div style="{SUB}">THREE DIRECTIONS · BOARDS A, B AND C TO THE RIGHT</div>{table}</div>'
        f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px">'
        f'<div style="{CARD};border-color:#2855D8"><div style="{SUB};color:#1F43AE">RECOMMENDATION</div><p style="{BODY};color:#14232C">B. It fixes five of the six faults, keeps one action in the first screen, and lets each system\'s own shape carry the page. A is the strongest first impression but hides two diagrams behind tabs; C serves the 30-second visitor best but is the busiest.</p></div>'
        f'<div style="{CARD}"><div style="{SUB}">WHAT STAYS IN EVERY OPTION</div><ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">{keep}</ul></div></div>'
        "</div>"
    )
    return doc("Rethink: three directions", [CSS_BASE, CSS_PAGE, CSS_FOCUS], body, "class Component extends DCLogic {\n  renderVals() { return {}; }\n}", props(1440, 1900))
