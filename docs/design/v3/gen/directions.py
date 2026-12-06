"""10: Home from scratch. Three directions, words and layout redone together.

Each direction board is a static frame of the whole page (figures paused on one
step), under a band that says what changes in the words, why the page looks
better for it, and what it costs. Board 10 compares the three and counts words
the same way for each, and for the Home that shipped.
"""
import re
from common import *
from home import status, timeline, spec, PR, GH, TILES
from system import BOARD, KICK, SUB, NOTE, BH1, LEAD, CARD, props

MAIN = "max-width:1200px;margin:0 auto;padding:0 48px"
H1 = "margin:0;font-size:56px;line-height:1.04;letter-spacing:-.04em;font-weight:600"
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

ROLES = [
    ("2025 TO 2026", "Knit", "I designed the AI pipeline of a research platform. Reports that took 2-3 days now take under an hour."),
    ("2023 TO 2024", "Epic! for Kids", "Search and recommendations for a children's reading app."),
    ("2019 TO 2023", "Osmo", "Worksheet recognition for a kids' learning product, across India and US teams."),
    ("2018 TO 2019", "Whodat", "A C++ feature detector for augmented reality."),
    ("2013 TO 2018", "IIT (BHU) Varanasi", "Computer Science. SN Bose Scholar; research intern at UC Berkeley with Professor Dawn Song."),
]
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


# ---------------------------------------------------------------- word counts


def words(html):
    """Visible words, counted the same way for every board: spec notes and holes left out."""
    html = re.sub(r'<sc-if value="\{\{ specs \}\}".*?</sc-if>', " ", html, flags=re.S)
    html = re.sub(r'<span class="spec"[^>]*>.*?</span>', " ", html)
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"\{\{[^}]*\}\}", " ", html).replace("&amp;", "&")
    return len([w for w in html.split() if re.search(r"[A-Za-z0-9]", w)])


COUNTS = {}


# ---------------------------------------------------------------- shared pieces


def fold(y=790, label="FOLD · 1440 × 790"):
    return (
        f'<div aria-hidden="true" style="position:absolute;left:0;right:0;top:{y}px;z-index:30;display:flex;align-items:center;gap:12px;{MICRO};color:{SPEC};pointer-events:none">'
        f'<span style="flex:1;border-top:1px dashed {SPEC}"></span>{label}<span style="width:48px;border-top:1px dashed {SPEC}"></span></div>'
    )


def note(text, style=""):
    return f'<span class="spec" style="{style}">{text}</span>'


def band(letter, name, idea, words_items, looks, costs, count):
    col = lambda head, items: (
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:{SPEC}">{head}</span>'
        + "".join(f'<p style="{SMALL};color:#14232C">{t}</p>' for t in items) + "</div>"
    )
    return (
        f'<div style="background:#ECEEF0;border-bottom:2px dashed {SPEC};padding:48px 120px;display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:48px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:{SPEC}">DIRECTION {letter} · HOME FROM SCRATCH</span>'
        f'<h1 style="{H2}">{name}</h1><p style="{BODY}">{idea}</p>'
        f'<p style="margin:8px 0 0;font:500 12px/1.6 {MONO};letter-spacing:.04em;color:#14232C">{count}</p></div>'
        f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px">{col("THE WORDS", words_items)}{col("WHY IT LOOKS BETTER", looks)}{col("WHAT IT COSTS", costs)}</div>'
        "</div>"
    )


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


def role_rows():
    """C8 with a name column: dates, the place, what I did there."""
    return '<div style="border-top:1px solid rgba(20,35,44,.18)">' + "".join(
        f'<div class="r8" style="display:grid;grid-template-columns:160px 200px minmax(0,1fr);gap:24px;align-items:baseline;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span style="{LABEL};color:#56646C">{m}</span><b style="font-size:17px;line-height:1.6;font-weight:600">{t}</b><span style="{BODY}">{x}</span></div>'
        for m, t, x in ROLES
    ) + "</div>"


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


def page(body):
    return f'<div class="pg" style="width:1440px;position:relative;background:#F6F7F8">{body}</div>'


def doc_board(title, board, vals, h):
    return doc(title, CSS, f'<div style="width:1440px;font-family:Geist,system-ui,sans-serif;color:#14232C">{board}</div>', js(vals), props(1440, h))


CSS_OPT = (
    ".spec{position:absolute;z-index:5;padding:2px 6px;border-radius:4px;background:#C2185B;color:#fff;"
    + MICRO
    + ";white-space:nowrap;pointer-events:none}.spread>div{flex-direction:row!important;gap:0!important}.spread>div>div{flex:1;padding:0 24px}"
    ".spread>div>div:first-child{padding-left:0;border-right:1px solid #2B3D47}.big .ff,.big .fl{--g:64px;--r:72px}.big .nd{min-height:72px;padding:16px}.big .nd b{font-size:17px}"
    ".r8{transition:background-color 120ms " + INOUT + "}.r8:hover{background:#ECEEF0}.r8:hover .tt{color:#1F43AE}"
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


def count(letter, first, body):
    COUNTS[letter] = (words(first), words(body))
    f, p = COUNTS[letter]
    hf, hp = home_counts()
    return f"{f} WORDS IN THE FIRST SCREEN, {p} ON THE PAGE · HOME TODAY: {hf} AND {hp}"


_HOME = {}


def home_counts():
    """The shipped Home board, counted the same way: the first screen is everything before section 01."""
    if not _HOME:
        import home
        d = home.build("h06", 1440, 6600, 790, "FOLD · 1440 × 790", "Home")
        body = d.split("</helmet>")[1].split("</x-dc>")[0]
        cut = body.index("01 · SELECTED WORK") if "01 · SELECTED WORK" in body else body.index("SELECTED WORK")
        first = body[: body.rfind("<section", 0, cut)]
        _HOME["v"] = (words(first), words(body))
    return _HOME["v"]


# ======================================================================= A · The index


def glyph_rail():
    """Six steps; the two inside the sandbox sit in a dashed box."""
    seg = lambda: '<span style="flex:1;height:6px;border-radius:2px;background:#14232C"></span>'
    return (
        '<div style="display:flex;flex-direction:column;gap:6px">'
        '<div style="display:flex;align-items:center;gap:4px">'
        + seg()
        + f'<span style="flex:2;display:flex;gap:4px;padding:4px;margin:-5px 0;border:1px dashed {COBALT};border-radius:4px">{seg()}{seg()}</span>'
        + seg() + seg() + seg()
        + f'</div><div style="display:flex;{MICRO};color:#56646C"><span style="flex:1"></span><span style="flex:2;text-align:center;color:#1F43AE">SANDBOX</span><span style="flex:3;text-align:right">PERSON</span></div></div>'
    )


def glyph_bars(rows_):
    return (
        '<div style="display:flex;flex-direction:column;gap:6px">'
        + "".join(
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 64px;gap:12px;align-items:center">'
            f'<div style="height:6px;border-radius:2px;background:#ECEEF0;overflow:hidden"><div style="height:6px;width:{v * 100:.0f}%;border-radius:2px;background:{c}"></div></div>'
            f'<span style="font:400 12px {MONO};color:{"#8A5E0E" if c == AMBER else "#1F43AE"}">{t}</span></div>'
            for v, t, c in rows_
        )
        + "</div>"
    )


INDEX = [
    ("01", "A coding agent for Slack and Jira requests", ("date", "MUDITA STUDIOS · NOW"),
     "Checked outside its sandbox; a person reviews every draft.", glyph_rail()),
    ("02", "Firecrawl's hosted MCP server, rebuilt", ("shipped", "FIRECRAWL · JULY 2026"),
     "Half the tool-metadata tokens, with the same task success.", glyph_bars([(1, "baseline", AMBER), (.5, "half", COBALT)])),
    ("03", "A harness that tests releases with real agents", ("previously", "FIRECRAWL · 2026"),
     "With the skill, 100% of runs reached the paper index; without it, 0%.", glyph_bars([(1, "100%", COBALT), (0, "0%", COBALT)])),
]


def option_a():
    head = (
        f'<div style="display:grid;grid-template-columns:48px minmax(0,5fr) minmax(0,4fr) 216px 24px;gap:24px;padding:0 8px 12px;{MICRO};color:#56646C">'
        "<span></span><span>SYSTEM</span><span>WHAT CHANGED</span><span>AT A GLANCE</span><span></span></div>"
    )
    index = head + '<div style="border-top:1px solid rgba(20,35,44,.28)">' + "".join(
        f'<a class="r8" style="display:grid;grid-template-columns:48px minmax(0,5fr) minmax(0,4fr) 216px 24px;gap:24px;align-items:center;padding:24px 8px;border-bottom:1px solid rgba(20,35,44,.18)">'
        f'<span style="font:500 12px {MONO};color:#1F43AE">{n}</span>'
        f'<span style="display:flex;flex-direction:column;gap:8px"><b class="tt" style="{TITLE}">{t}</b>{status(*st)}</span>'
        f'<span style="{SMALL}">{line}</span>{g}<span class="arw">↓</span></a>'
        for n, t, st, line, g in INDEX
    ) + "</div>"
    first = header() + (
        f'<section style="{MAIN};padding-top:56px;display:flex;flex-direction:column">'
        + identity("AI ENGINEER SINCE 2018 · REMOTE, INDIA")
        + f'<h1 style="{H1};margin-top:32px">I build AI agents and the tools they use.</h1>'
        + f'<p style="{LEADS};margin-top:20px;max-width:780px">I work at Mudita Studios and write Agent Experience, a guide to how agents use software. Before that, Firecrawl (YC S22).</p>'
        + f'<div style="position:relative;margin-top:64px">{note("THE LIST IS THE HERO · NO FIGURE UNTIL THE READER SCROLLS", "top:-36px;right:0")}{index}</div>'
        + "</section>"
    )

    def cap(label, inner):
        return f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{MICRO};color:#56646C">{label}</span>{inner}</div>'

    def plate(st, title, pnl, c1, c2, c3, spec_note=""):
        return (
            '<article style="position:relative;display:flex;flex-direction:column;gap:24px">'
            + (note(spec_note, "top:-28px;left:0") if spec_note else "")
            + f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:24px"><h3 style="{H3}">{title}</h3>{status(*st)}</div>'
            + pnl
            + '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px">'
            + cap("WHAT IT DOES", c1) + cap("WHAT CHANGED", c2) + cap("EVIDENCE", c3) + "</div></article>"
        )

    p1 = plate(
        ("date", "MUDITA STUDIOS · SINCE MAY 2026"), "A coding agent that answers Slack and Jira requests with pull requests",
        panel("FIG. 1 · INSIDE THE CODING AGENT", f'<div class="big">{flow_html("g")}</div>', 2, 6, FLOW_CAPS[2], pad=40),
        f'<p style="{SMALL}">Someone asks for a change in Slack or Jira. The agent writes it in a fresh sandbox with no credentials, and a second model that did not write the code reviews the diff.</p>',
        f'<p style="{SMALL}">A request comes back as a draft pull request that has already passed tests and browser checks the agent could not touch. The bot cannot merge; a person does.</p>',
        resume_chip(), "PLATE · THE FIGURE ACROSS THE COLUMN, A THREE-PART CAPTION UNDER IT",
    )
    p2 = plate(
        ("shipped", "SHIPPED · FIRECRAWL · JULY 2026"), "Firecrawl's hosted MCP server, rebuilt",
        panel("FIG. 2 · THE HOSTED MCP SERVER", f'<div class="spread">{ba_html("m")}</div>', 3, 3, BA_REST, right=toggle(), playing=False, pad=40),
        f'<p style="{SMALL}">Agents reach Firecrawl through it. I rebuilt it on Firecrawl\'s OAuth, with one endpoint for accounts and one that needs none. Firecrawl\'s Claude and Codex connectors run on it.</p>',
        f'<div style="display:flex;flex-direction:column;gap:16px">{MCP_MEASURES}<span style="{MICRO};color:#56646C">PAIRED A/B TEST AGAINST THE PUBLISHED BUILD</span></div>',
        chips(MCP_CHIPS),
    )
    p3 = plate(
        ("previously", "PREVIOUSLY · FIRECRAWL · MAY TO SEPTEMBER 2026"), "The Agent Experience harness",
        panel("FIG. 3 · INSIDE THE HARNESS", f'<div class="big">{loop_html("l")}</div>', 6, 6, LOOP_REST, right="", playing=False, pad=40),
        f'<p style="{SMALL}">Before a release shipped, Claude Code, Codex, Cursor and OpenCode ran the new build against the published one. What they found went into the docs, API, MCP server and site, and the next run tested the fix.</p>',
        f'<div style="display:flex;flex-direction:column;gap:16px">{HARNESS_MEASURES}</div>',
        chips(HARNESS_CHIPS),
    )
    half = lambda idx, label, title, items, w: (
        f'<div style="display:flex;flex-direction:column;gap:32px">{sec_head(idx, label, title)}{rows(items, w)}</div>'
    )
    rest = (
        f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:96px">'
        + sec_head("01", "WORK", "How each one works.", "All merged pull requests") + p1 + p2 + p3 + "</section>"
        + f'<section style="{MAIN};padding-top:128px;display:flex;flex-direction:column;gap:40px;position:relative">'
        + note("ONE ROW PER ROLE UNDER THE TIMELINE · THE SIX TILES GO", "top:104px;right:48px")
        + sec_head("02", "BACKGROUND", "Production ML since 2018.") + plain_timeline() + role_rows() + "</section>"
        + f'<section style="{MAIN};padding-top:128px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px">'
        + half("03", "WRITING", "Agent Experience.", [(d, t, "") for d, t in GUIDES], 112)
        + half("04", "ON THE SIDE", "Built on the side.", [("2026", n, "") for n, _ in SIDE], 64)
        + "</section>"
        + f'<section style="{MAIN};padding-top:128px;padding-bottom:64px">{closing()}</section>'
    )
    c = count("A", first, first + rest)
    board = band(
        "A", "The index.",
        "Words and hairlines carry the first screen: a statement on one line, one sentence of context, and a numbered list of the work in which every row says what changed. Nothing moves until the reader scrolls. Below, each system is a plate: its figure across the whole column, and a caption in three parts under it.",
        ["The statement drops to nine words and fits on one line.",
         "One sentence replaces the positioning paragraph and the proof line.",
         "Each work card becomes a row: what the system is, what changed, a small glyph.",
         "Background becomes one row per role; side projects and writing keep only their titles."],
        ["One type size per job, so the hierarchy reads at a glance.",
         "The figures appear once each, at full width, where they have room.",
         "Captions run in three even columns, so no column sits empty."],
        ["The first screen has no figure; the concept of systems shown running starts at the first scroll.",
         "Three full-width plates make the page long.",
         "The quietest of the three; it relies on type set well."],
        c,
    ) + page(first + fold() + rest)
    return doc_board("Direction A: The index", board, f"g: flow(2, true), m: ba(3, false), l: loop(6, false), {SG_VALS}", 5800)


# ======================================================================= B · The map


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
        inner = box(False) + line + f'<span style="display:inline-flex;align-items:center;padding:3px;border:1px dashed {COBALT};border-radius:4px">{box(False)}{line}{box(False)}{line}{box(False)}</span>'
    return f'<span style="display:inline-flex;align-items:center">{inner}</span>'


def option_b():
    hero = (
        f'<section style="{MAIN};padding-top:40px;display:flex;flex-direction:column;gap:24px">'
        f'<h1 style="{H1}">I build agents, the tools they call, and the tests that check both.</h1>'
        '<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr) auto;gap:48px;align-items:center">'
        + identity("AI ENGINEER · REMOTE, INDIA")
        + f'<p style="{SMALL};font-size:17px">AI engineer since 2018. I build AI products at Mudita Studios and write Agent Experience; before that, Firecrawl (YC S22).</p>'
        + button("See each part ↓") + "</div>"
        + '<div class="ink" style="position:relative;background:#0E1A21;border-radius:12px;padding:28px 40px;display:flex;flex-direction:column;gap:20px;color:#E6ECEF">'
        + note("FIG. 0, NEW · THE ONLY LOOP · A PULSE WALKS THE PATH, THE MARKS LIGHT IN TURN", "top:-10px;left:24px")
        + f'<div style="display:flex;justify-content:space-between;align-items:center;{LABEL};color:#8FA1AB"><span>FIG. 0 · WHERE EACH SYSTEM SITS ON AN AGENT\'S PATH</span><span style="display:flex;align-items:center;gap:16px">{live()}{ctl("Pause")}</span></div>'
        + f'<div class="fig">{map_fig(0)}</div>'
        + f'<div style="border-top:1px solid #2B3D47;padding-top:20px">{legend(0)}</div>'
        + "</div></section>"
    )
    first = header() + hero

    def chapter(i, st, title, paras, extra, pnl, flip=False, spec_note=""):
        text = (
            '<div style="display:flex;flex-direction:column;gap:20px">'
            f'<div style="display:flex;align-items:center;gap:12px">{zoom(i)}<span style="{LABEL};color:#1F43AE">{MARKS[i][0]}</span></div>'
            f'{status(*st)}<h3 style="{H3L}">{title}</h3>'
            + "".join(f'<p style="{BODY}">{p}</p>' for p in paras)
            + extra + "</div>"
        )
        cols = "minmax(0,8fr) minmax(0,4fr)" if flip else "minmax(0,4fr) minmax(0,8fr)"
        return (
            f'<article style="position:relative;display:grid;grid-template-columns:{cols};gap:48px;align-items:start">'
            + (note(spec_note, "top:-28px;left:0") if spec_note else "")
            + (pnl + text if flip else text + pnl) + "</article>"
        )

    ch1 = chapter(
        0, ("date", "MUDITA STUDIOS · SINCE MAY 2026"), "A coding agent that answers Slack and Jira with pull requests",
        ["Someone asks for a change. The agent writes it in a sandbox with no credentials, a second model reviews the diff, and only a patch leaves.",
         "Tests and browser checks run again outside the sandbox. A person reviews the draft; the bot cannot merge."],
        resume_chip(), panel("FIG. 1 · INSIDE THE AGENT", flow_html("g"), 2, 6, FLOW_CAPS[2]),
        spec_note="EACH CHAPTER ZOOMS INTO ONE MARK · ITS FIGURE APPEARS ONLY HERE",
    )
    ch2 = chapter(
        1, ("shipped", "SHIPPED · FIRECRAWL · JULY 2026"), "Firecrawl's hosted MCP server, rebuilt",
        ["The old server took the API key in the URL, and its sign-in was wired wrong. I rebuilt it on Firecrawl's OAuth, with one endpoint for accounts and one that needs none."],
        f'<div style="display:flex;flex-direction:column;gap:16px;padding:20px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">{MCP_MEASURES}</div>{chips(MCP_CHIPS)}',
        panel("FIG. 2 · INSIDE THE TOOLS", ba_html("m"), 3, 3, BA_REST, right=toggle(), playing=False), flip=True,
    )
    ch3 = chapter(
        2, ("previously", "PREVIOUSLY · FIRECRAWL · 2026"), "The Agent Experience harness",
        ["Before a release shipped, Claude Code, Codex, Cursor and OpenCode ran the new build against the published one. Every finding went back into the product, and the next run tested the fix."],
        f'<div style="display:flex;flex-direction:column;gap:16px;padding:20px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">{HARNESS_MEASURES}</div>{chips(HARNESS_CHIPS)}',
        panel("FIG. 3 · INSIDE THE TESTS", loop_html("l"), 6, 6, LOOP_REST, right="", playing=False),
    )
    tiles = '<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px">' + "".join(
        f'<div style="display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid {COBALT if i == 0 else "rgba(20,35,44,.12)"}">'
        f'<span style="{LABEL};color:#14232C">{lab}</span><span style="{SMALL}">{text}</span><span style="font:400 12px {MONO};color:#56646C">{meta}</span></div>'
        for i, (lab, text, meta, _) in enumerate(TILES[1:5])
    ) + "</div>"
    rest = (
        f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:96px">'
        + sec_head("01", "WORK", "Each part, up close.", "All merged pull requests") + ch1 + ch2 + ch3 + "</section>"
        + f'<section style="{MAIN};padding-top:128px;display:flex;flex-direction:column;gap:40px">'
        + sec_head("02", "BEFORE AGENTS", "Production ML since 2018.") + plain_timeline() + tiles + "</section>"
        + f'<section style="{MAIN};padding-top:128px;display:flex;flex-direction:column;gap:32px">'
        + sec_head("03", "WRITING", "Agent Experience.") + rows([(d, t, "") for d, t in GUIDES], 112) + "</section>"
        + f'<section style="{MAIN};padding-top:96px;display:flex;flex-direction:column;gap:32px">'
        + sec_head("04", "ON THE SIDE", "Built on the side.") + rows([("2026", n, x) for n, x in SIDE], 64) + "</section>"
        + f'<section style="{MAIN};padding-top:128px;padding-bottom:64px">{closing()}</section>'
    )
    c = count("B", first, first + rest)
    board = band(
        "B", "The map.",
        "One new figure carries the first screen: the path from a person, through an agent, to the tools it calls and the product behind them, with each system marked where it sits. It is the only figure that loops. Each chapter below zooms into one mark and opens its own figure, so no diagram appears twice.",
        ["The statement names exactly what the map shows: agents, the tools they call, the tests.",
         "One line of context; the proof line and the card blurbs go, because the marks carry the names and the chapters carry the numbers.",
         "Chapters are titled by their place on the path: the agent, the tools, the tests."],
        ["The first screen is one picture with three marks, not a figure beside a stack of text.",
         "A small copy of the map opens each chapter, so the page reads as one system, zoomed.",
         "Charts sit in the text column beside the figure they belong to."],
        ["The map is a new figure to draw, animate and keep true. It shows a generic path; it must not suggest the three systems call each other.",
         "Two companies share one picture; the labels have to keep them apart."],
        c,
    ) + page(first + fold() + rest)
    return doc_board("Direction B: The map", board, f"g: flow(2, true), m: ba(3, false), l: loop(6, false), {SG_VALS}", 5420)


# ======================================================================= C · One screen each


SCREEN = 726  # 790 less the 64px header that stays on top


def option_c():
    contents = [("02", "The coding agent"), ("03", "The hosted MCP server"), ("04", "The harness"), ("05", "Before agents"), ("06", "Writing")]
    strip = (
        '<nav style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-top:1px solid rgba(20,35,44,.28)">'
        + "".join(
            f'<span class="r8" style="display:flex;flex-direction:column;gap:6px;padding:16px 16px 0 {0 if i == 0 else 16}px;{"" if i == 0 else "border-left:1px solid rgba(20,35,44,.12)"}">'
            f'<span style="font:500 12px {MONO};color:#1F43AE">{n}</span><span class="tt" style="font-size:15px;font-weight:500">{t} ↓</span></span>'
            for i, (n, t) in enumerate(contents)
        )
        + "</nav>"
    )
    s1 = (
        f'<section style="{MAIN};height:{SCREEN}px;display:flex;flex-direction:column;justify-content:space-between;padding-top:56px;padding-bottom:40px;position:relative">'
        + note("SCREEN 1 · THE STATEMENT, THE FACE, THE CONTENTS", "top:24px;left:48px")
        + '<div style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:64px;align-items:center">'
        + '<div style="display:flex;flex-direction:column;gap:24px">'
        + f'<span style="{LABEL};color:#56646C">HIMADRI MISHRA · REMOTE, INDIA</span>'
        + f'<h1 style="{H1}">I build agents, and the MCP servers and CLIs they run on.</h1>'
        + f'<p style="{LEADS}">AI engineer since 2018. I build AI products at Mudita Studios and write Agent Experience, a guide to how agents use software. Before that, Firecrawl (YC S22).</p>'
        + button("See the work ↓") + "</div>"
        + f'<img src="{PORTRAIT}" alt="{NAME}" style="justify-self:end;width:360px;height:360px;border-radius:12px;object-fit:cover">'
        + "</div>" + strip + "</section>"
    )
    first = header((1, 6)) + s1

    def screen(n, kick, st, h2, body, spec_note="", gap=24):
        return (
            f'<section style="{MAIN};height:{SCREEN}px;display:flex;flex-direction:column;gap:{gap}px;padding-top:40px;padding-bottom:32px;position:relative">'
            + (note(spec_note, "top:12px;left:48px") if spec_note else "")
            + f'<div style="display:flex;justify-content:space-between;align-items:center;gap:24px"><span style="{LABEL};color:#1F43AE">{n} · {kick}</span>{status(*st) if st else ""}</div>'
            + f'<h2 style="{H2}">{h2}</h2>' + body + "</section>"
        )

    s2 = screen(
        "02", "A CODING AGENT FOR SLACK AND JIRA", ("date", "MUDITA STUDIOS · SINCE MAY 2026"),
        "A request in Slack comes back as a checked pull request.",
        '<div style="display:grid;grid-template-columns:minmax(0,8fr) minmax(0,4fr);gap:48px;align-items:start">'
        + panel("FIG. 1 · INSIDE THE CODING AGENT", flow_html("g"), 2, 6, FLOW_CAPS[2])
        + '<div style="display:flex;flex-direction:column;gap:16px">'
        + f'<p style="{BODY}">Someone asks for a change in Slack or Jira. The agent writes it in a fresh sandbox with no credentials, and a second model that did not write the code reviews the diff.</p>'
        + f'<p style="{BODY}">Tests run again outside the sandbox and pages load in a real browser. The bot cannot merge; a person reviews the draft.</p>'
        + resume_chip() + "</div></div>",
        "EACH SYSTEM IS ONE SCREEN · THE TITLE SAYS WHAT CHANGED",
    )
    s3 = screen(
        "03", "FIRECRAWL'S HOSTED MCP SERVER", ("shipped", "SHIPPED · FIRECRAWL · JULY 2026"),
        "Agents load half the tool-metadata tokens, with the same task success.",
        '<div style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:start">'
        + panel("FIG. 2 · THE HOSTED MCP SERVER", ba_html("m"), 3, 3, None, right=toggle(), playing=False)
        + '<div style="display:flex;flex-direction:column;gap:16px">'
        + f'<p style="{SMALL}">I rebuilt it on Firecrawl\'s OAuth, replacing an API key in the URL and a sign-in that was wired wrong: one endpoint for accounts, one that needs none. Firecrawl\'s Claude and Codex connectors run on it.</p>'
        + f'<div style="display:flex;flex-direction:column;gap:16px;padding:20px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">{MCP_MEASURES}</div>'
        + chips(MCP_CHIPS[:3]) + "</div></div>",
    )
    s4 = screen(
        "04", "THE AGENT EXPERIENCE HARNESS", ("previously", "PREVIOUSLY · FIRECRAWL · MAY TO SEPTEMBER 2026"),
        "With the skill, agents reached the paper index in every run.",
        '<div style="display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:start">'
        + '<div style="display:flex;flex-direction:column;gap:16px">'
        + f'<p style="{SMALL}">Before a release shipped, Claude Code, Codex, Cursor and OpenCode ran the new build against the published one. Every finding went back into the product, and the next run tested the fix.</p>'
        + f'<div style="display:flex;flex-direction:column;gap:16px;padding:20px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)">{HARNESS_MEASURES}</div>'
        + chips(HARNESS_CHIPS) + "</div>"
        + panel("FIG. 3 · INSIDE THE HARNESS", loop_html("l"), 6, 6, None, right="", playing=False)
        + "</div>",
    )
    s5 = screen(
        "05", "BEFORE AGENTS", None, "Production ML since 2018.",
        f'<div style="padding-top:16px">{plain_timeline()}</div>' + role_rows(),
    )
    s6 = (
        f'<section style="{MAIN};padding-top:40px;padding-bottom:64px;display:flex;flex-direction:column;gap:32px">'
        + f'<span style="{LABEL};color:#1F43AE">06 · WRITING AND ON THE SIDE</span>'
        + '<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px">'
        + f'<div style="display:flex;flex-direction:column;gap:24px"><h2 style="{H2}">Agent Experience.</h2>{rows([(d, t, "") for d, t in GUIDES], 112)}</div>'
        + f'<div style="display:flex;flex-direction:column;gap:24px"><h2 style="{H2}">Built on the side.</h2>{rows([("2026", n, "") for n, _ in SIDE], 64)}</div>'
        + "</div>" + closing() + "</section>"
    )
    rest = s2 + s3 + s4 + s5 + s6
    folds = fold(790, "SCREEN 1 ENDS · 1440 × 790") + "".join(fold(790 + SCREEN * i, f"SCREEN {i + 1} ENDS") for i in range(1, 5))
    c = count("C", first, first + rest)
    board = band(
        "C", "One screen each.",
        "The page is paced like a talk. Each part takes exactly one screen: the first holds the statement, a large portrait and a contents line; each system then gets a screen of its own, titled by what changed, with its figure, two short paragraphs and its numbers. The header counts the screens.",
        ["Each system's title is its result: a request comes back as a checked pull request; half the tokens; every run reached the index.",
         "The statement keeps its keywords (MCP servers, CLIs) but drops SDKs and the proof line.",
         "The first screen keeps only the statement, one sentence, the portrait and the contents."],
        ["Every screen is composed on its own, so nothing is squeezed and nothing runs empty.",
         "A large portrait makes the first screen personal; the figures get a screen each.",
         "The progress line and counter in the header show where the reader is."],
        ["The first screen shows no work, only the contents line.",
         "Six full screens; on a phone they become ordinary sections.",
         "The portrait file is 460 pixels square; a larger photo would be needed to show it at 360."],
        c,
    ) + page(first + folds + rest)
    return doc_board("Direction C: One screen each", board, f"g: flow(2, true), m: ba(3, false), l: loop(6, false), {SG_VALS}", 4770)


# ======================================================================= 10 · Overview


def overview():
    for f in (option_a, option_b, option_c):
        if not COUNTS or f.__name__[-1].upper() not in COUNTS:
            f()
    hf, hp = home_counts()
    cnt = lambda L: COUNTS[L]
    faults = [
        ("It says the same thing four times.", f"The statement, the positioning paragraph, the proof line and three card blurbs each describe the same work: {hf} words before the first scroll."),
        ("Every block has the same weight.", "A paragraph, a line of proof, a figure and three cards all compete; nothing leads."),
        ("The figure repeats.", "The coding agent in the hero appears again one scroll down, in the same ink panel."),
        ("Proof sits away from its claim.", "Numbers are in the proof line and under the figures, not beside the sentence they support."),
    ]
    flist = "".join(
        f'<div style="display:grid;grid-template-columns:40px 320px minmax(0,1fr);gap:16px;padding:16px 0;border-top:1px solid rgba(20,35,44,.18)">'
        f'<span style="font:400 12px {MONO};color:#1F43AE">0{i + 1}</span><b style="font-size:17px;font-weight:600">{h}</b><span style="{BODY}">{t}</span></div>'
        for i, (h, t) in enumerate(faults)
    )
    table_rows = [
        ("Idea", "The list is the hero; figures as full-width plates.", "One map of an agent's path; chapters zoom into it.", "One screen per part, paced like a talk."),
        ("First screen", "Type only: statement, one sentence, three rows.", "Statement, one line, the map with three marks.", "Statement, portrait, contents line."),
        ("Statement", "I build AI agents and the tools they use.", "I build agents, the tools they call, and the tests that check both.", "I build agents, and the MCP servers and CLIs they run on."),
        ("Words, first screen", f"{cnt('A')[0]}", f"{cnt('B')[0]}", f"{cnt('C')[0]}"),
        ("Words, whole page", f"{cnt('A')[1]}", f"{cnt('B')[1]}", f"{cnt('C')[1]}"),
        ("Figures", "Three, once each, at full width.", "Four: the map, then one per chapter.", "Three, one per screen."),
        ("New to the system", "The index row; the three-part caption.", "The map figure; the chapter mark.", "The screen counter in the header; the contents line."),
        ("Main risk", "Quiet; no figure in the first screen.", "The map must stay a generic path.", "The first screen shows no work."),
    ]
    table = (
        '<div style="display:grid;grid-template-columns:200px repeat(3,minmax(0,1fr));gap:0 24px">'
        + "".join(f'<span style="{MICRO};color:#56646C;padding:12px 0;border-bottom:1px solid rgba(20,35,44,.28)">{h}</span>' for h in ["", "A · THE INDEX", "B · THE MAP (RECOMMENDED)", "C · ONE SCREEN EACH"])
        + "".join(
            f'<b style="font-size:15px;font-weight:600;padding:16px 0;border-bottom:1px solid rgba(20,35,44,.18)">{r[0]}</b>'
            + "".join(f'<span style="{SMALL};padding:16px 0;border-bottom:1px solid rgba(20,35,44,.18);{"color:#14232C" if j == 1 else ""}">{c}</span>' for j, c in enumerate(r[1:]))
            for r in table_rows
        )
        + "</div>"
    )
    keep = "".join(
        f'<li style="{BODY}">{t}</li>'
        for t in [
            "Tokens, colours, type, components C1 to C16, the three diagram forms and the play model.",
            "The proof rules: every number beside its pull request or resume line, no em dashes, no contractions, under 1,200 words.",
            "The first screen fits 1440 by 790.",
        ]
    )
    body = (
        f'<div class="pg" style="{BOARD};gap:72px">'
        f'<div style="display:flex;flex-direction:column;gap:16px;max-width:920px"><div style="{KICK}">10 · HOME FROM SCRATCH · 6 DEC 2026</div>'
        f'<h1 style="{BH1}">Three new directions for Home, words included.</h1>'
        f'<p style="{LEAD}">The shipped Home and the first three options are gone from this canvas. These three start again from the words: each first screen says one thing, once, and leaves the detail to the figures below it.</p></div>'
        f'<div style="display:flex;flex-direction:column;gap:16px"><div style="{SUB}">WHY THE WORDS HURT THE PAGE TODAY</div><div style="border-bottom:1px solid rgba(20,35,44,.18)">{flist}</div></div>'
        f'<div style="display:flex;flex-direction:column;gap:16px"><div style="{SUB}">THREE DIRECTIONS · BOARDS A, B AND C BELOW · HOME TODAY: {hf} WORDS IN THE FIRST SCREEN, {hp} ON THE PAGE</div>{table}</div>'
        f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px">'
        f'<div style="{CARD};border-color:#2855D8"><div style="{SUB};color:#1F43AE">RECOMMENDATION</div><p style="{BODY};color:#14232C">B. The map puts the whole statement in one picture with few words, and every later figure zooms into it, so the page keeps the idea of systems shown running without repeating a diagram. A is the safest and calmest; C shows the figures best but makes the reader scroll before seeing any work.</p></div>'
        f'<div style="{CARD}"><div style="{SUB}">WHAT STAYS IN ALL THREE</div><ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">{keep}</ul></div></div>'
        "</div>"
    )
    return doc("Home from scratch: three directions", [CSS_BASE, CSS_PAGE, CSS_FOCUS], body, "class Component extends DCLogic {\n  renderVals() { return {}; }\n}", props(1440, 1810))
