"""02 Foundations, 03 Components, 04 Motion, 05 Diagrams."""
import json
from common import *
from home import status, chip, C5, H2, H3, BODY, SEGS, MUDITA, FIRECRAWL, TICKS, YEARS

J = lambda x: json.dumps(x, ensure_ascii=False)
BOARD = "width:1440px;box-sizing:border-box;padding:72px 120px 96px;font-family:Geist,system-ui,sans-serif;color:#14232C;background:#F6F7F8;display:flex;flex-direction:column"
KICK = f"font:500 12px/1.4 {MONO};letter-spacing:.08em;color:#1F43AE"
SUB = f"{LABEL};color:#56646C"
NOTE = "margin:0;font-size:14px;line-height:1.5;color:#56646C"
BH1 = "margin:0;font-size:56px;line-height:1.02;letter-spacing:-.04em;font-weight:600"
LEAD = "margin:0;font-size:21px;line-height:1.5;color:#3D4D56"
CARD = "background:#fff;border:1px solid rgba(20,35,44,.12);border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:16px"
INK = "background:#0E1A21;border-radius:12px;padding:32px;display:flex;flex-direction:column;gap:16px;color:#E6ECEF"


def intro(kick, title, lead):
    return f'<div style="display:flex;flex-direction:column;gap:16px;max-width:860px"><div style="{KICK}">{kick}</div><h1 style="{BH1}">{title}</h1><p style="{LEAD}">{lead}</p></div>'


def block(label, inner, note=None, gap=16):
    n = f'<p style="{NOTE}">{note}</p>' if note else ""
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px"><div style="{SUB}">{label}</div>{inner}{n}</div>'


def props(w, h):
    return J({"$preview": {"width": w, "height": h}})


STATIC_JS = "class Component extends DCLogic {\n  renderVals() { return {}; }\n}"

# ======================================================================= 02 Foundations


def swatch(hexv, name, use, border=False, dark=False):
    b = "border:1px solid rgba(20,35,44,.18);" if border else ""
    tc, mc = ("#E6ECEF", "#8FA1AB") if dark else ("#14232C", "#56646C")
    return (
        f'<div style="display:flex;flex-direction:column;gap:8px"><div style="height:64px;border-radius:8px;background:{hexv};{b}"></div>'
        f'<b style="font-weight:500;font-size:14px;color:{tc}">{name}</b><span style="font:400 12px/1.5 {MONO};color:{mc}">{hexv}<br>{use}</span></div>'
    )


def foundations():
    reading = [("#F6F7F8", "pearl", "page", True), ("#FFFFFF", "paper", "cards", True), ("#ECEEF0", "pearl-warm", "fills, tracks", False),
               ("#14232C", "graphite", "text, 16:1", False), ("#3D4D56", "graphite-soft", "body, 9.6:1", False), ("#56646C", "muted", "meta, 5.7:1", False)]
    ink = [("#0E1A21", "ink", "system panels"), ("#16252E", "ink-2", "lit node"), ("#111F27", "ink-3", "upcoming node"),
           ("#2B3D47", "ink-line", "rules, upcoming border"), ("#3A4E59", "ink-edge", "lit border, zones"), ("#55697A", "ink-rail", "upcoming edge, 3.1:1"),
           ("#8FA1AB", "ink-muted", "labels, 6.6:1"), ("#C9D3D8", "ink-soft", "lit node text"), ("#E6ECEF", "ink-text", "text on ink")]
    accent = [("#2855D8", "cobalt", "the one action"), ("#1F43AE", "cobalt-dark", "indices, hover"), ("#18368F", "cobalt-press", "pressed"),
              ("#E8EEFC", "cobalt-wash", "C5 figure, chip hover"), ("#4C7DFF", "cobalt-bright", "active on ink, 4.8:1"), ("#9DB6FF", "cobalt-light", "active sublabel, 7.6:1"),
              ("#16254A", "cobalt-night", "active node fill"), ("#1F8A4C", "live", "status dot"), ("#197A42", "live-text", "status label, 5.0:1"),
              ("#6FE3A1", "live-on-ink", "PLAYING on ink"), ("#D9A55B", "before", "chart fill, on ink"), ("#8A5E0E", "before-text", "on paper, 5.7:1")]
    g = lambda n: f"display:grid;grid-template-columns:repeat({n},minmax(0,1fr));gap:16px"
    type_rows = [
        ("h1 · 56/1.02 · 600 · -4%", "phones 34", '<span style="font-size:56px;line-height:1.02;letter-spacing:-.04em;font-weight:600">What I built.</span>'),
        ("h2 · 40/1.08 · 600 · -3%", "phones 28", '<span style="font-size:40px;line-height:1.08;letter-spacing:-.03em;font-weight:600">Three systems, each shown running.</span>'),
        ("h3 · 24/1.25 · 600 · -2%", "records", '<span style="font-size:24px;line-height:1.25;letter-spacing:-.02em;font-weight:600">Errors an agent can act on</span>'),
        ("title · 20/1.25 · 600", "cards", '<span style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">The hosted MCP server, rebuilt</span>'),
        ("lead · 21/1.5", "phones 17", '<span style="font-size:21px;line-height:1.5;color:#3D4D56">I build AI products at Mudita Studios and write Agent Experience.</span>'),
        ("body · 17/1.6 · 64ch", "", '<span style="font-size:17px;line-height:1.6;color:#3D4D56">The old server took the API key in the URL, and its OAuth flow was wired wrong.</span>'),
        ("caption · 15/1.6", "buttons, tiles, cards", '<span style="font-size:15px;line-height:1.6;color:#3D4D56">A ticket in, a draft pull request out.</span>'),
        ("small · 14/1.5", "nav, notes", '<span style="font-size:14px;line-height:1.5;color:#56646C">Section gap 128 on desktop, 80 on phones.</span>'),
        ("label · mono 12 · 500 · +8%", "", f'<span style="{LABEL}">FIRECRAWL · JULY 2026</span>'),
        ("figure · mono 13", "chart values", f'<span style="font:400 13px {MONO}">half · same · 100% · 67%</span>'),
        ("micro · mono 11 · 500 · +8%", "diagram labels", f'<span style="{MICRO}">PATCH ONLY · REPLY · SAME PR</span>'),
    ]
    trow = lambda a, b, c: (
        f'<div style="display:grid;grid-template-columns:200px minmax(0,1fr);align-items:baseline;gap:24px;padding:12px 0;border-bottom:1px solid rgba(20,35,44,.12)">'
        f'<span style="font:400 12px/1.5 {MONO};color:#56646C">{a}<br>{b}</span>{c}</div>'
    )
    space = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="width:16px;height:{v}px;background:#14232C"></div><span style="font:400 11px {MONO};color:#56646C">{v}</span></div>'
        for v in [4, 8, 12, 16, 24, 32, 48, 64, 96, 128]
    )
    radius = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="width:56px;height:56px;border:1.5px solid #14232C;border-radius:{r}px"></div><span style="font:400 11px {MONO};color:#56646C">{r} · {u}</span></div>'
        for r, u in [(0, "rules"), (2, "bars"), (4, "figure"), (6, "controls"), (8, "nodes"), (12, "cards")]
    )
    elev = (
        '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">'
        f'<div style="height:96px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);display:flex;align-items:flex-end;padding:12px;font:400 11px {MONO};color:#56646C">e0 · rest · hairline</div>'
        f'<div style="height:96px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);box-shadow:0 12px 32px -12px rgba(14,26,33,.28);transform:translateY(-3px);display:flex;align-items:flex-end;padding:12px;font:400 11px {MONO};color:#56646C">e1 · hover · lift 3px</div>'
        f'<div style="height:96px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);outline:2px solid #2855D8;outline-offset:2px;display:flex;align-items:flex-end;padding:12px;font:400 11px {MONO};color:#1F43AE">focus · 2px ring, 2px gap</div>'
        "</div>"
    )
    body = (
        f'<div style="{BOARD};gap:64px;min-height:2200px">'
        + intro("02 · FOUNDATIONS", "Two surfaces, one accent, one type family.", "Pearl is for reading. Ink is for systems: every diagram and the closing block sit on it, so a dark panel always means “this is how it works”. Every value on the screens traces to this board.")
        + block("COLOUR · READING SURFACE", f'<div style="{g(6)}">' + "".join(swatch(h, n, u, b) for h, n, u, b in reading) + "</div>")
        + block("COLOUR · SYSTEM SURFACE (INK) · NODE AND EDGE STATES IN 05", f'<div style="{INK}"><div style="{g(9)}">' + "".join(swatch(h, n, u, h == "#0E1A21", True) for h, n, u in ink) + "</div></div>")
        + block(
            "COLOUR · ACCENT AND SIGNAL",
            f'<div style="{g(6)}">' + "".join(swatch(h, n, u, h == "#E8EEFC") for h, n, u in accent) + "</div>",
            "Cobalt marks the one action or the one active step in a view; cobalt-dark is for section indices and hover. Text links are graphite and underlined. "
            "Green is the status dot and its label, and the merged mark in evidence chips; RUNNING is used only for a system the owner confirms is in use today. "
            "In charts, before is amber (#D9A55B fills, #8A5E0E text) and after is cobalt: blue against orange stays apart for colour-blind readers. "
            "Magenta #C2185B marks review annotations on this canvas and never ships.",
        )
        + '<div style="display:grid;grid-template-columns:minmax(0,8fr) minmax(0,4fr);gap:48px">'
        + block("TYPE · GEIST AND GEIST MONO · ELEVEN SIZES, NOTHING ELSE", "".join(trow(*r) for r in type_rows), None, 0)
        + '<div style="display:flex;flex-direction:column;gap:48px">'
        + block("SPACE · 4PX BASE", f'<div style="display:flex;align-items:flex-end;gap:8px">{space}</div>', "Sections 128 apart on desktop, 80 on phones. Cards 24 inside, figure panels 32 (16 on phones), the closing block 48 (24 on phones).")
        + block("RADIUS", f'<div style="display:flex;flex-wrap:wrap;gap:16px">{radius}</div>')
        + block("ELEVATION AND FOCUS", elev, "One elevation, for hover. Focus is an outline on every control: #2855D8 on pearl, #4C7DFF on ink (4.8:1). The active node's ring is a state, not an elevation.")
        + block("GRID", '<span style="font-size:15px;line-height:1.6;color:#3D4D56">1200 max, 12 columns, 24 gutter, margins clamp(20, 4%, 48). Records and the hero split 5/7 and 7/5; both stack under 900. Under 600 the section anchors hide and rows wrap. Widths are read from the page container, so the phone board is the same markup as Home.</span>')
        + "</div></div></div>"
    )
    return doc("Foundations", [CSS_BASE], body, STATIC_JS, props(1440, 2200))


# ======================================================================= 03 Components

COMP_CSS = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_LIFT, CSS_ARW, CSS_BTN, CSS_CHIP, CSS_ROW, CSS_CTL, CSS_BAR,
            f".seg{{transition:background-color 120ms {INOUT}}}"] + FIG_CSS


def components():
    from homepage import legend, map_fig, zoom, MARKS
    btn = lambda label, bg, extra="": f'<span style="height:48px;display:flex;align-items:center;justify-content:center;gap:8px;border-radius:6px;background:{bg};color:#fff;font-weight:500;font-size:15px;{extra}">{label}</span>'
    sec = lambda label, bg, col, extra="": f'<span style="height:48px;display:flex;align-items:center;justify-content:center;border-radius:6px;background:{bg};border:1px solid rgba(20,35,44,.28);color:{col};font-weight:500;font-size:15px;{extra}">{label}</span>'
    st_cap = f'font:400 11px {MONO};color:#56646C'
    c1 = (
        '<div style="background:#F6F7F8;border:1px solid rgba(20,35,44,.12);border-radius:12px;overflow:hidden">'
        '<div style="height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 24px;border-bottom:1px solid rgba(20,35,44,.12)">'
        '<div style="display:flex;align-items:center;gap:24px">'
        '<a href="#" aria-label="Home" style="width:44px;height:44px;display:flex;align-items:center;justify-content:center"><span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px">HM</span></a>'
        '<nav aria-label="Sections" style="display:flex;gap:4px;font-size:14px">'
        '<a href="#" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;background:#ECEEF0">Work</a>'
        '<a href="#" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;color:#56646C">Background</a>'
        '<a href="#" class="q" style="height:44px;padding:0 12px;display:flex;align-items:center;border-radius:6px;color:#56646C">Writing</a></nav></div>'
        '<a href="#" class="q" style="height:44px;padding:0 16px;display:flex;align-items:center;border-radius:6px;border:1px solid rgba(20,35,44,.28);font-size:14px;font-weight:500">Resume</a></div>'
        '<div style="height:2px"><div style="height:2px;width:34%;background:#14232C"></div></div></div>'
    )
    c2 = (
        '<div style="display:grid;grid-template-columns:96px repeat(4,minmax(0,1fr));gap:12px;align-items:center">'
        + "".join(f'<span style="{st_cap}">{t}</span>' for t in ["", "REST", "HOVER", "PRESS", "FOCUS"])
        + f'<span style="{st_cap}">primary</span>' + btn("See the three systems ↓", "#2855D8") + btn("See the three systems ↓", "#1F43AE") + btn("See the three systems ↓", "#18368F", "transform:translateY(1px) scale(.98)") + btn("See the three systems ↓", "#2855D8", "outline:2px solid #2855D8;outline-offset:2px")
        + f'<span style="{st_cap}">secondary</span>' + sec("Download the resume", "transparent", "#14232C") + sec("Download the resume", "#14232C", "#fff") + sec("Download the resume", "#0E1A21", "#fff", "transform:translateY(1px) scale(.98)") + sec("Download the resume", "transparent", "#14232C", "outline:2px solid #2855D8;outline-offset:2px")
        + f'<span style="{st_cap}">arrow link</span><a href="#" style="height:44px;display:inline-flex;align-items:center;color:#1F43AE;font-weight:500;font-size:15px">Every role and date →</a><a href="#" style="height:44px;display:inline-flex;align-items:center;color:#14232C;font-weight:500;font-size:15px;text-decoration:underline;text-underline-offset:4px">Every role and date →</a><span></span><span></span>'
        + "</div>"
    )
    c34 = (
        '<div style="display:flex;flex-wrap:wrap;gap:0 8px">' + chip("#", "firecrawl-mcp-server #308") + chip("#", "skills #10") + chip("#", "Resume, Mudita Studios", "") + "</div>"
        '<div style="display:flex;flex-wrap:wrap;gap:24px">'
        f'<span style="display:inline-flex;align-items:center;gap:8px;{LABEL};color:#197A42"><span style="width:8px;height:8px;border-radius:50%;background:#1F8A4C;animation:pulse 2s ease-in-out infinite"></span>RUNNING</span>'
        + status("shipped", "SHIPPED · JULY 2026") + status("previously", "PREVIOUSLY") + status("date", "SINCE MAY 2026")
        + "</div>"
        f'<p style="{BODY};max-width:52ch">Agents load {C5("half the tool-metadata tokens")} with task success unchanged, in a paired A/B test.</p>'
    )
    tabcard = lambda sel, label, st, title, line, w: (
        f'<a href="#" class="lift" style="position:relative;overflow:hidden;display:flex;flex-direction:column;gap:8px;padding:24px;border-radius:12px;background:#fff;border:1px solid {"rgba(40,85,216,.45)" if sel else "rgba(20,35,44,.12)"}">'
        f'<span style="position:absolute;left:0;right:0;top:0;height:2px;background:#2855D8;transform-origin:left;transform:scaleX({w})"></span>'
        f'<span style="display:flex;justify-content:space-between;gap:8px;{LABEL};color:#56646C"><span>{label}</span>{st}</span>'
        f'<b style="font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600">{title}</b><span style="font-size:15px;line-height:1.6;color:#3D4D56">{line} <span class="arw">→</span></span></a>'
    )
    c612 = (
        '<div style="display:grid;grid-template-columns:minmax(0,8fr) minmax(0,4fr);gap:24px;align-items:start">'
        f'<div class="ink" style="background:#0E1A21;border-radius:12px;padding:32px">{legend(0)}</div>'
        + tabcard(False, "THE THREE SYSTEMS", "", "See each one running, on the home page", "The coding agent, the hosted MCP server and the harness.", 0)
        + "</div>"
    )
    c1718 = (
        '<div style="display:flex;flex-direction:column;gap:24px">'
        f'<div class="ink fig" style="background:#0E1A21;border-radius:12px;padding:32px">{map_fig(1)}</div>'
        '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;padding:24px;border-radius:12px;border:1px dashed rgba(20,35,44,.28)">'
        + "".join(f'<div style="display:flex;align-items:center;gap:12px">{zoom(i)}<span style="{LABEL};color:#1F43AE">{MARKS[i][0]}</span></div>' for i in range(3))
        + "</div></div>"
    )
    tile = lambda sel, label, text, meta: (
        f'<button type="button" class="lift" aria-pressed="{"true" if sel else "false"}" style="text-align:left;padding:24px;border-radius:12px;background:#fff;border:1px solid {"#2855D8" if sel else "rgba(20,35,44,.12)"};display:flex;flex-direction:column;gap:8px;color:#14232C;font:inherit">'
        f'<span style="{LABEL}">{label}</span><span style="font-size:15px;line-height:1.6;color:#3D4D56">{text}</span><span style="font:400 12px {MONO};color:#56646C">{meta}</span></button>'
    )
    c7 = '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">' + tile(True, "AGENTS AND TOOLS", "Coding agents, MCP servers, CLIs, SDKs and the harnesses that test them.", "2026 · Mudita Studios, Firecrawl") + tile(False, "COMPUTER VISION", "Worksheet recognition, and feature detection for augmented reality.", "2018 to 2023 · Osmo, Whodat") + "</div>"
    c8 = (
        '<div style="border-top:1px solid rgba(20,35,44,.18)">'
        f'<a href="#" class="r8" style="display:grid;grid-template-columns:120px minmax(0,1fr) 64px 24px;gap:16px;align-items:center;min-height:56px;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)"><span style="font:400 12px {MONO};color:#56646C">12 Oct 2026</span><span class="tt" style="font-weight:500">What does an AX engineer do?</span><span style="{MICRO};color:#56646C">GUIDE</span><span class="arw">↗</span></a>'
        f'<div style="display:grid;grid-template-columns:120px minmax(0,1fr) auto;gap:16px;align-items:center;padding:16px 8px;border-bottom:1px solid rgba(20,35,44,.18)"><span style="font:400 12px {MONO};color:#56646C">2026</span><span style="font-size:15px;line-height:1.6"><b style="font-weight:600">Qwen3.6-35B on an 8 GB laptop GPU.</b> <span style="color:#3D4D56">At {C5("43 tokens per second")}.</span></span>{chip("#", "RESULTS.md", "")}</div>'
        "</div>"
    )
    c910 = (
        '<div style="display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:24px">'
        f'<div style="display:flex;flex-direction:column;gap:12px;padding:24px;border-radius:12px;border:1px dashed rgba(20,35,44,.28)"><div style="display:flex;justify-content:space-between;align-items:center;min-height:44px;{LABEL}"><span style="color:#1F43AE">01 · WORK</span><a href="#" class="q" style="height:44px;display:inline-flex;align-items:center;padding:0 8px;border-radius:6px;color:#56646C">ALL MERGED PULL REQUESTS ↗</a></div><span style="{H2}">Each part, up close.</span></div>'
        '<div class="ink" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px;padding:48px;border-radius:12px;background:#0E1A21;color:#E6ECEF">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><span style="{LABEL};color:#8FA1AB">THE FULL RECORD</span><span style="{H2}">Resume, and where I write.</span></div>'
        '<div style="display:flex;flex-direction:column;gap:16px"><a href="#" class="btn btnb" style="height:48px;padding:0 24px;display:inline-flex;align-items:center;border-radius:6px;background:#4C7DFF;color:#0E1A21;font-weight:600;font-size:15px">Read the resume →</a>'
        '<div style="display:flex;gap:8px;font-size:14px">' + "".join(f'<a href="#" class="ql" style="height:44px;padding:0 12px;display:inline-flex;align-items:center;border-radius:6px;border:1px solid #2B3D47">{t} ↗</a>' for t in ["Agent Experience", "GitHub", "LinkedIn", "X"]) + "</div></div></div></div>"
    )
    c11 = (
        '<div style="display:flex;gap:24px;align-items:center"><div class="ink" style="background:#0E1A21;border-radius:12px;padding:24px">'
        + toggle_c11("tg", True) + "</div>" + toggle_c11("tg", False) + "</div>"
    )
    c13 = (
        '<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:48px;align-items:start;padding:24px;border:1px dashed rgba(20,35,44,.28);border-radius:12px">'
        '<div style="display:flex;flex-direction:column;gap:16px">'
        + f'<div style="display:flex;align-items:center;gap:12px">{zoom(1)}<span style="{LABEL};color:#1F43AE">{MARKS[1][0]}</span></div>'
        + status("shipped", "SHIPPED · FIRECRAWL · JULY 2026")
        + f'<span style="{H3}">Firecrawl\'s hosted MCP server, rebuilt</span>'
        + "".join(f'<span style="height:12px;width:{w}%;border-radius:2px;background:#ECEEF0"></span>' for w in [100, 92, 96, 70])
        + f'<span style="{SUB}">C18 MARK · C4 STATUS · H3 · BODY 17 · C14 · C3</span></div>'
        '<div style="height:280px;border-radius:12px;background:#0E1A21;display:flex;align-items:center;justify-content:center;color:#8FA1AB;' + MICRO + '">FIGURE PANEL · A FORM FROM 05 · PLAYER</div></div>'
    )
    c14 = chart_mcp("cmp", "cs")
    tl_seg = "".join(
        f'<span class="seg" style="position:absolute;top:0;bottom:0;left:{l}%;width:{w}%;border-radius:2px;background:{"#2855D8" if i in (1, 2) else "#ECEEF0"};color:{"#fff" if i in (1, 2) else "#56646C"};display:flex;align-items:center;padding-left:8px;overflow:hidden;white-space:nowrap;font-size:12px;font-weight:500">{n}</span>'
        for i, (n, l, w, _) in enumerate(SEGS)
    ) + f'<span style="position:absolute;top:0;bottom:0;left:{MUDITA[0]}%;width:{MUDITA[1]}%;border-radius:2px;background:#ECEEF0"></span>'
    c15 = (
        '<div style="display:flex;flex-direction:column;gap:4px">'
        f'<div style="position:relative;height:16px"><span class="ml" style="position:absolute;right:.5%;color:#56646C">MUDITA STUDIOS ↓</span></div>'
        f'<div style="position:relative;height:32px"><span style="position:absolute;left:0;right:0;top:50%;height:1px;background:repeating-linear-gradient(90deg,rgba(20,35,44,.28) 0 4px,transparent 4px 8px)"></span>{tl_seg}</div>'
        f'<div style="position:relative;height:16px"><span style="position:absolute;top:4px;height:8px;left:{FIRECRAWL[0]}%;width:{FIRECRAWL[1]}%;border-radius:2px;background:#ECEEF0"></span><span class="ml" style="position:absolute;top:0;right:calc({100 - FIRECRAWL[0]:.2f}% + 8px);color:#56646C">FIRECRAWL →</span></div>'
        '<div style="position:relative;height:32px;border-top:1px solid rgba(20,35,44,.18)">'
        + "".join(f'<span style="position:absolute;top:0;left:{t}%;width:1px;height:6px;background:#56646C"></span>' for t in TICKS)
        + "".join(f'<span style="position:absolute;top:8px;left:{x}%;{"" if a == "left" else "transform:translateX(-50%);"}font:400 12px {MONO};color:#56646C">{y}</span>' for y, x, a in YEARS)
        + "</div></div>"
    )
    c16 = (
        '<div style="display:flex;align-items:center;gap:12px"><img src="/_blob/2e70a4fc5c7a4072d5dafbc2f9396814" alt="Himadri Mishra" style="width:48px;height:48px;border-radius:12px;object-fit:cover">'
        f'<div style="display:flex;flex-direction:column;gap:4px"><b style="font-size:15px;line-height:1.25;font-weight:600">Himadri Mishra</b><span style="{LABEL};color:#56646C">AI ENGINEER · REMOTE, INDIA</span></div></div>'
    )
    two = lambda a, b: f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px">{a}{b}</div>'
    body = (
        f'<div class="pg" style="{BOARD};gap:64px;min-height:3840px">'
        + intro("03 · COMPONENTS", "Eighteen parts, each with its states.", "Every block on the screens is one of these. Hover the cards, rows, chips and tiles on this board, and press the toggle: they respond the way the site does.")
        + block("C1 · SITE HEADER · STICKY, 64PX, OPAQUE", c1, "Opaque pearl with a hairline; no blur. The HM mark is graphite inside a 44px target, so the hero keeps the only cobalt. Three section anchors and a quiet Resume button. The 2px graphite bar tracks scroll depth (goal gradient). Under 600 the anchors hide.")
        + two(
            block("C2 · BUTTON · 48PX · REST, HOVER, PRESS, FOCUS", c2, "One filled button per screen. Press: 1px down and .98 in 80ms. Focus: a 2px outline 2px out. Arrows: → a page, ↗ outside, ↓ in-page or download. Arrow links get a 44px target."),
            block("C3 EVIDENCE · C4 STATUS · C5 FIGURE", c34, "Chips show 32px inside a 44px target; the green dot means merged. RUNNING (green dot, #197A42 label) only for a system the owner confirms is in use; SHIPPED is graphite, PREVIOUSLY a ring, and a date alone needs no dot. A figure stays at body size in mono on cobalt-wash."),
        )
        + block("C17 PATH MAP · FIG. 0 · C18 CHAPTER MARK", c1718, "C17: a person, an agent, its tools and the product, in the node and edge states of 05, with a dashed zone around the part agents touch and three numbered pins, one per system. It is the only loop: each mark for 3 seconds, then a beat at rest with every part lit. Under 760px of figure width it runs top to bottom, the pins in a left column. C18: the map in miniature, the record's part in cobalt (the tests box the whole path); it opens each record, before the status.")
        + block("C12 MAP MARKS · THE WORK, UNDER FIG. 0 · C6 CARD", c612, "C12: one mark per system under a hairline: kicker in micro, title 17/600, meta in micro, a 2px track whose cobalt-bright bar fills with transform over the mark's 3 seconds and jumps back without animating. Hover or focus selects the mark in FIG. 0 and pauses it; a click goes to the record. Three columns, stacked under 900. C6: the card, now only on the resume page; hover lifts 3px and the arrow turns cobalt-dark.")
        + two(
            block("C7 · CAPABILITY TILE · A BUTTON", c7, "Click selects and lights the tile's years on C15 (aria-pressed). Selection stays until another tile is chosen; hover only lifts."),
            block("C8 · LIST ROW · LINK ROW AND EVIDENCE ROW", c8, "Hairlines between rows, square ends. A link row is one target with ↗; when a line carries a number, the right slot holds the C3 chip for its source instead."),
        )
        + block("C9 SECTION HEAD · C10 CLOSING BLOCK", c910, "C9: mono index and label in cobalt-dark, an optional quiet link, the h2. C10: ink, padding 48 (24 on phones), title 40, one cobalt-bright button with ink text, then the four places to go further.")
        + two(
            block("C11 · SEGMENTED TOGGLE · PRESS IT", c11, "A radiogroup of two buttons with aria-checked. The thumb moves with transform in 320ms (out curve). It moves emphasis in a before-and-after figure and its chart; it never flips by itself."),
            block("C16 · IDENTITY", c16, "Portrait 48 at radius 12, the name in 15/600 and the role as a label. No status dot beside the name: a live dot there reads as “available”."),
        )
        + block("C13 · RECORD", c13, "The work record: text 4 columns, figure 8, the middle record flipped; stacked under 900, text first. C18 mark, C4 status, h3, body, then a C14 chart when the record has a measurement and the C3 chips; the figure panel holds one form from 05 with its player.")
        + two(
            block("C14 · CHART · TWO BARS PER METRIC", c14, "12px bars at radius 2 on a pearl-warm track, value in mono 13. Before in #D9A55B with #8A5E0E text, after in #2855D8 with #1F43AE text; both always show. Bars grow once with transform (560ms out) when the chart is in view."),
            block("C15 · TIMELINE · TO SCALE", c15, "2013 to 2027 on one axis, ticks at every boundary and years under them. The gap from May 2024 to May 2025 stays empty, and concurrent roles take a second lane. Lit segments follow the selected C7 tile."),
        )
        + "</div>"
    )
    js = (
        "class Component extends DCLogic {\n"
        "  constructor(props) { super(props); this.state = { after: true }; }\n"
        "  renderVals() {\n"
        "    const a = this.state.after;\n"
        "    return {\n"
        "      tg: { thumb: a ? 'translateX(100%)' : 'translateX(0)', bChecked: a ? 'false' : 'true', aChecked: a ? 'true' : 'false', bC: a ? '#8FA1AB' : '#FFFFFF', aC: a ? '#FFFFFF' : '#8FA1AB', showBefore: () => this.setState({ after: false }), showAfter: () => this.setState({ after: true }) },\n"
        "      cs: { b1: 1, a1: 0.5, b2: 1, a2: 1, bo: a ? 0.55 : 1, ao: a ? 1 : 0.55 }\n"
        "    };\n"
        "  }\n"
        "}"
    )
    return doc("Components", COMP_CSS, body, js, props(1440, 3840))


# ======================================================================= 04 Motion

MOTION_CSS = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_LIFT, CSS_BTN, CSS_CTL, CSS_BAR] + FIG_CSS + [
    "@keyframes riseB{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}@keyframes headA{from{transform:translateX(0)}to{transform:translateX(100%)}}@keyframes headB{from{transform:translateX(0)}to{transform:translateX(100%)}}",
    CSS_REDUCE,
]


def motion():
    dur = [("--dur-instant", "80ms", "Press"), ("--dur-fast", "120ms", "Colour on hover"), ("--dur-base", "200ms", "Hover lift, arrows"),
           ("--dur-slow", "320ms", "Node states, toggle thumb, pages"), ("--dur-figure", "560ms", "Mark rise, chart bars"), ("--dur-step", "3000ms", "One step or mark")]
    durs = '<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px">' + "".join(
        f'<div style="{CARD};gap:4px"><span style="font:400 12px {MONO};color:#56646C">{a}</span><b style="font-size:24px;font-weight:600;letter-spacing:-.02em">{b}</b><span style="font-size:15px;color:#3D4D56">{c}</span></div>' for a, b, c in dur
    ) + "</div>"
    tl_row = lambda name, left, w, col: (
        f'<div style="display:grid;grid-template-columns:160px minmax(0,1fr);gap:12px;align-items:center"><span style="font-size:14px">{name}</span>'
        f'<div style="position:relative;height:12px;background:#ECEEF0;border-radius:2px"><span style="position:absolute;left:{left}%;width:{w}%;height:12px;border-radius:2px;background:{col}"></span></div></div>'
    )
    m1 = (
        f'<div style="{CARD}">'
        f'<div style="display:flex;justify-content:space-between;{SUB}"><span>M1 · THE FIRST SCREEN, 0 TO 6 S</span><span>MARKS RISE 16PX · 560MS · OUT</span></div>'
        '<div style="position:relative;display:flex;flex-direction:column;gap:8px">'
        f'<div style="position:absolute;top:-4px;bottom:20px;left:172px;right:0;z-index:2;pointer-events:none"><span style="position:absolute;top:0;bottom:0;left:0;width:2px;background:#C2185B;animation:{H("head")}"></span></div>'
        + tl_row("Header and all text", 0, 0.6, "#14232C")
        + tl_row("Map mark 1", 0, 9.3, "#2855D8") + tl_row("Map mark 2", 1.3, 9.3, "#2855D8") + tl_row("Map mark 3", 2.7, 9.3, "#2855D8")
        + tl_row("FIG. 0 at rest", 0, 50, "#55697A") + tl_row("FIG. 0 mark 1", 50, 50, "#4C7DFF")
        + f'<div style="display:grid;grid-template-columns:160px minmax(0,1fr);gap:12px;font:400 11px {MONO};color:#56646C"><span></span><div style="display:flex;justify-content:space-between"><span>0</span><span>1.5</span><span>3</span><span>4.5</span><span>6 S</span></div></div>'
        "</div>"
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">Text is there on first paint: nothing a visitor reads waits for motion. Only the three map marks rise, 80ms apart, once. FIG. 0 opens at rest with every part lit, then lights one mark every 3 seconds.</span>'
        '<div style="display:flex;align-items:center;gap:16px"><div style="flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px">'
        + "".join(f'<div style="height:56px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12);animation:{H(f"r{i}")}"></div>' for i in range(3))
        + f'</div><button type="button" class="btn" onClick="{H("replay")}" style="height:48px;padding:0 24px;border-radius:6px;border:0;background:#2855D8;color:#fff;font-size:15px;font-weight:500">Replay ↻</button></div>'
        "</div>"
    )
    m2 = (
        f'<div style="{CARD}">'
        f'<span style="{SUB}">M2 · ONE DIAGRAM STEP · STATES FROM 05</span>'
        f'<div class="ink fig" style="{INK};padding:24px">{flow_html("m2")}</div>'
        f'<div style="display:flex;align-items:center;gap:16px"><button type="button" class="btn" onClick="{H("m2Play")}" style="height:48px;padding:0 24px;border-radius:6px;border:0;background:#2855D8;color:#fff;font-size:15px;font-weight:500">{H("m2Label")}</button><span style="font-size:15px;line-height:1.6;color:#3D4D56">{H("m2Cap")}</span></div>'
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">The edge into a step turns cobalt-bright and its dash flows (only while playing); the node turns cobalt in 320ms on the in-out curve. One active node at a time; done steps stay lit, upcoming ones dim but readable.</span>'
        "</div>"
    )
    m3 = (
        f'<div style="{CARD}">'
        f'<span style="{SUB}">M3 · THE MAP MARKS IN TURN (C12)</span>'
        f'<div class="ink" style="{INK};padding:24px"><div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px">'
        + "".join(
            f'<div style="position:relative;padding-top:16px;display:flex;flex-direction:column;gap:4px"><span style="position:absolute;left:0;right:0;top:0;height:2px;border-radius:2px;background:#2B3D47;overflow:hidden"><span style="display:block;height:2px;background:#4C7DFF;transform-origin:left;transform:scaleX({H(f"m3.s{i}")});transition:{H(f"m3.t{i}")}"></span></span>'
            f'<span style="font:500 11px {MONO};letter-spacing:.08em;color:{H(f"m3.b{i}")}">0{i + 1} · {t}</span></div>'
            for i, t in enumerate(["THE AGENT", "THE TOOLS", "THE TESTS"])
        )
        + "</div></div>"
        f'<div style="display:flex;align-items:center;gap:16px"><button type="button" class="btn" onClick="{H("m3Play")}" style="height:48px;padding:0 24px;border-radius:6px;border:0;background:#2855D8;color:#fff;font-size:15px;font-weight:500">{H("m3Label")}</button>'
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">The bar of each mark fills with transform, linear over its 3 seconds, and jumps back without animating. Hover or focus a mark to select it.</span></div>'
        "</div>"
    )
    m4 = (
        f'<div style="{CARD}">'
        f'<span style="{SUB}">M4 · BEFORE AND AFTER (C11 AND C14) · PRESS IT</span>'
        f'<div class="ink" style="align-self:flex-start;background:#0E1A21;border-radius:12px;padding:16px">{toggle_c11("m4", True)}</div>'
        + chart_mcp("mo", "m4c")
        + '<span style="font-size:15px;line-height:1.6;color:#3D4D56">Both states always show. The thumb slides 320ms with transform; emphasis moves with opacity in 120ms. Nothing flips by itself.</span>'
        "</div>"
    )
    m5 = (
        f'<div style="{CARD}">'
        f'<span style="{SUB}">M5 · HOVER AND PRESS</span>'
        '<div style="display:flex;gap:16px;align-items:center">'
        f'<div class="lift" style="flex:1;padding:24px;border-radius:12px;background:#fff;border:1px solid rgba(20,35,44,.12)"><span style="font:400 11px {MONO};color:#56646C">HOVER ME</span><div style="font-size:15px;font-weight:600;margin-top:4px">The hosted MCP server, rebuilt</div></div>'
        '<button type="button" class="btn" style="height:48px;padding:0 24px;border-radius:6px;border:0;background:#2855D8;color:#fff;font-size:15px;font-weight:500">Press me</button></div>'
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">Lift 3px with e1 in 200ms on the standard curve; the border does not change, so a selected tile keeps its cobalt. Press: 1px down and .98 in 80ms.</span>'
        "</div>"
    )
    model = lambda t, s: f'<div style="flex:1;padding:16px;border-radius:8px;border:1px solid #3A4E59;background:#16252E;color:#C9D3D8"><b style="font-weight:600;font-size:15px;color:#E6ECEF">{t}</b><div style="font:400 11px/1.5 {MONO};color:#8FA1AB;margin-top:4px">{s}</div></div>'
    arr = '<span style="color:#8FA1AB">→</span>'
    m6 = (
        f'<div style="{CARD}">'
        f'<span style="{SUB}">M6 · ONE PLAY MODEL FOR EVERY FIGURE</span>'
        f'<div class="ink" style="{INK};flex-direction:row;align-items:center;gap:8px;padding:24px">'
        + model("At rest", "every step lit, summary caption") + arr + model("60% in view", "once per visit") + arr + model("Plays once", "3 s a step, controls live") + arr + model("Back at rest", "Play replays")
        + "</div>"
        '<span style="font-size:15px;line-height:1.6;color:#3D4D56">FIG. 0 in the hero is the one exception and the only autoplay: it lights the mark of each system for 3 seconds, then rests a beat, and stops on hover, on focus, under half in view, in a hidden tab, and with its own Pause button. Under reduced motion nothing starts by itself; every figure shows its rest state and keeps its controls.</span>'
        "</div>"
    )
    curve = lambda name, d, use: (
        f'<div style="display:flex;flex-direction:column;gap:8px"><svg role="img" aria-label="{name} curve" viewBox="-6 -6 132 132" width="100%" height="128" style="background:#F6F7F8;border-radius:8px"><path d="M0 120 L120 0" stroke="#ECEEF0" stroke-width="1" fill="none"></path><path d="{d}" stroke="#2855D8" stroke-width="2.5" fill="none"></path></svg>'
        f'<b style="font-weight:600;font-size:15px">{name}</b><span style="font:400 12px {MONO};color:#56646C">{use}</span></div>'
    )
    curves = (
        f'<div style="{CARD}"><span style="{SUB}">EASING · FOUR CURVES</span><div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px">'
        + curve("Standard", "M0 120 C24 120 0 0 120 0", "(.2, 0, 0, 1) · hover, press")
        + curve("Out", "M0 120 C19 0 36 0 120 0", "(.16, 1, .3, 1) · rise, bars, thumb")
        + curve("In-out", "M0 120 C54 120 24 0 120 0", "(.45, 0, .2, 1) · colour, node states")
        + curve("Linear", "M0 120 L120 0", "progress bar, edge dash")
        + "</div></div>"
    )
    rules = (
        f'<div style="{CARD}"><span style="{SUB}">RULES</span><div style="font-size:15px;line-height:1.6;color:#3D4D56;display:flex;flex-direction:column;gap:8px">'
        "<span>• Animate transform, opacity and colour. Two named exceptions: the active edge's dash, and the active node's ring. No blur, no width or left, no layout shift; space for results is reserved.</span>"
        "<span>• One autoplay per page, FIG. 0, with a visible Pause. Every other figure plays once in view and has Play, previous, next and step bars.</span>"
        "<span>• Loops: the live dot and the active edge, only while a figure plays. A paused dot is still.</span>"
        "<span>• Entrances play once and only for the three map marks. No parallax, scroll-jacking, pinning, typing effects or count-ups.</span>"
        "<span>• Reduced motion: no timers, no entrances, colour changes in 120ms, every control stays.</span>"
        "</div></div>"
    )
    two = lambda a, b: f'<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px">{a}{b}</div>'
    body = (
        f'<div class="pg" style="{BOARD};gap:48px;min-height:2600px">'
        + intro("04 · MOTION", "Motion explains order. It never decorates.", "Six durations, four curves, one play model. Every pattern below is what the screens use; press the buttons to run them.")
        + durs + m1 + two(m2, m3) + two(m4, m5) + m6 + two(curves, rules)
        + "</div>"
    )
    js = (
        "class Component extends DCLogic {\n"
        "  constructor(props) { super(props); this.state = { k: 0, m2: 3, m2p: false, m3: 0, m3k: 3, m3p: false, after: true }; this.t = {}; }\n"
        "  componentWillUnmount() { Object.keys(this.t).forEach((k) => clearInterval(this.t[k])); }\n"
        "  run(key, n, done) {\n"
        "    clearInterval(this.t[key]);\n"
        "    this.t[key] = setInterval(() => { const v = this.state[key] + 1; if (v >= n) { clearInterval(this.t[key]); done(); } else this.setState({ [key]: v }); }, 3000);\n"
        "  }\n"
        "  renderVals() {\n"
        "    const s = this.state, v = s.k % 2 === 0 ? '' : 'B', e = 'cubic-bezier(.16,1,.3,1)';\n"
        + JS_HELPERS
        + "    const m2 = flow(s.m2 >= 3 ? 6 : s.m2, s.m2p);\n"
        "    const m2c = ['A request arrives.', 'The agent works in the sandbox.', 'A second model reviews the diff.'];\n"
        "    const on = (i) => s.m3p && i === s.m3k;\n"
        "    const a = s.after;\n"
        "    return {\n"
        "      replay: () => this.setState({ k: s.k + 1 }),\n"
        "      head: 'head' + (v || 'A') + ' 6000ms linear both',\n"
        "      r0: 'rise' + v + ' 560ms ' + e + ' 0ms backwards', r1: 'rise' + v + ' 560ms ' + e + ' 80ms backwards', r2: 'rise' + v + ' 560ms ' + e + ' 160ms backwards',\n"
        "      m2,\n"
        "      m2Label: s.m2p ? 'Playing' : 'Play',\n"
        "      m2Cap: s.m2 >= 3 ? 'At rest: every step lit.' : m2c[s.m2],\n"
        "      m2Play: () => { if (this.state.m2p) return; this.setState({ m2: 0, m2p: true }); this.run('m2', 3, () => this.setState({ m2: 3, m2p: false })); },\n"
        "      m3: { b0: on(0) ? '#9DB6FF' : '#8FA1AB', b1: on(1) ? '#9DB6FF' : '#8FA1AB', b2: on(2) ? '#9DB6FF' : '#8FA1AB',\n"
        "        s0: on(0) ? '1' : '0', s1: on(1) ? '1' : '0', s2: on(2) ? '1' : '0',\n"
        "        t0: on(0) ? 'transform 3000ms linear' : 'none', t1: on(1) ? 'transform 3000ms linear' : 'none', t2: on(2) ? 'transform 3000ms linear' : 'none' },\n"
        "      m3Label: s.m3p ? 'Playing' : 'Play',\n"
        "      m3Play: () => { if (this.state.m3p) return; this.setState({ m3k: 0, m3p: true }); this.run('m3k', 3, () => this.setState({ m3k: 3, m3p: false })); },\n"
        "      m4: { thumb: a ? 'translateX(100%)' : 'translateX(0)', bChecked: a ? 'false' : 'true', aChecked: a ? 'true' : 'false', bC: a ? '#8FA1AB' : '#FFFFFF', aC: a ? '#FFFFFF' : '#8FA1AB', showBefore: () => this.setState({ after: false }), showAfter: () => this.setState({ after: true }) },\n"
        "      m4c: { b1: 1, a1: 0.5, b2: 1, a2: 1, bo: a ? 0.55 : 1, ao: a ? 1 : 0.55 }\n"
        "    };\n"
        "  }\n"
        "}"
    )
    return doc("Motion system", MOTION_CSS, body, js, props(1440, 2600))


# ======================================================================= 05 Diagrams

DIAG_CSS = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_KEYS, CSS_DASH, CSS_CTL, CSS_BAR, CSS_CHIP] + FIG_CSS + [CSS_REDUCE]


def diagrams():
    from homepage import map_fig, map_fig_v
    def form_row(k, F, label, html, desc, n):
        compact = (
            '<div class="ink" style="background:#0E1A21;border-radius:12px;padding:32px;display:flex;flex-direction:column;gap:24px;color:#E6ECEF">'
            f'<div style="{LABEL};color:#8FA1AB">COMPACT · UNDER 480 PX · THE HERO AND PHONES</div>'
            f'<div class="fig" role="img" aria-label="{desc}">{html}</div>'
            f'<p style="margin:0;font-size:15px;line-height:1.6;color:#E6ECEF">{H(k + ".caption")}</p></div>'
        )
        return (
            '<div style="display:grid;grid-template-columns:640px minmax(0,1fr);gap:24px;align-items:start">'
            + record_panel("d05", k, label + " · RECORD WIDTH, 480 PX AND UP", html, desc, "", n)
            + compact + "</div>"
        )

    legend_node = lambda name, b, bg, c, sh, sc, note: (
        f'<div style="display:flex;flex-direction:column;gap:8px"><div class="nd" style="border-color:{b};background:{bg};color:{c};box-shadow:{sh}"><b>{name}</b><small style="color:{sc}">sublabel</small></div>'
        f'<span style="font:400 11px/1.5 {MONO};color:#8FA1AB">{note}</span></div>'
    )
    legend_edge = lambda name, col, dashed: (
        f'<div style="display:flex;flex-direction:column;gap:8px"><div class="eh" style="height:24px"><span class="ln" style="background:{"repeating-linear-gradient(90deg," + col + " 0 6px,transparent 6px 12px)" if dashed else col}"></span><span class="hd hr" style="color:{col}"></span></div>'
        f'<span style="font:400 11px/1.5 {MONO};color:#8FA1AB">{name}</span></div>'
    )
    legend = (
        f'<div class="ink" style="{INK};gap:24px"><div style="{LABEL};color:#8FA1AB">STATES · ONE ACTIVE NODE AT A TIME</div>'
        '<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:24px;align-items:start">'
        + legend_node("Lit", "#3A4E59", "#16252E", "#C9D3D8", "none", "#8FA1AB", "AT REST AND DONE<br>#16252E · #3A4E59<br>text #C9D3D8, 10.6:1")
        + legend_node("Active", "#4C7DFF", "#16254A", "#FFFFFF", "0 0 0 4px rgba(76,125,255,.18)", "#9DB6FF", "ACTIVE<br>#16254A · #4C7DFF<br>ring 4px at 18%")
        + legend_node("Upcoming", "#2B3D47", "#111F27", "#8FA1AB", "none", "#8FA1AB", "UPCOMING<br>#111F27 · #2B3D47<br>text #8FA1AB, 6.3:1")
        + legend_edge("LIT EDGE · #8FA1AB", "#8FA1AB", False)
        + legend_edge("ACTIVE EDGE · #4C7DFF<br>DASH FLOWS WHILE PLAYING", "#4C7DFF", True)
        + legend_edge("UPCOMING EDGE · #55697A, 3.1:1", "#55697A", False)
        + "</div></div>"
    )
    principles = (
        '<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;font-size:15px;line-height:1.6;color:#3D4D56">'
        + "".join(
            f'<div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid #14232C;padding-top:16px"><b style="color:#14232C;font-weight:600">{t}</b>{d}</div>'
            for t, d in [
                ("From the code", "Every node and arrow matches how the system works, and every word lives in site.ts."),
                ("One active step", "Cobalt marks the active step only. At rest every step is lit; while playing, done steps stay lit and upcoming ones dim."),
                ("Orthogonal, on a grid", "Three columns with 48px gutters (24 compact). 8px node radius, 2px edges, 7px heads, labels in mono 11 beside their edge."),
                ("A map, three forms, a chart", "The path map in the hero; flow, before and after, and loop, each at two widths; the C14 chart. Nothing else is drawn."),
            ]
        )
        + "</div>"
    )
    chart_spec = (
        '<div style="display:grid;grid-template-columns:640px minmax(0,1fr);gap:24px;align-items:start">'
        + chart_mcp("d05", "cs")
        + f'<div style="{CARD}"><span style="{SUB}">THE CHART</span><div style="font-size:15px;line-height:1.6;color:#3D4D56;display:flex;flex-direction:column;gap:8px">'
        "<span>• A metric name in caption 15, then one row per state: key in micro, a 12px bar at radius 2 on a pearl-warm track, the value in mono 13.</span>"
        "<span>• Before #D9A55B with #8A5E0E text; after #2855D8 with #1F43AE text. Both always show; C11 only moves emphasis (opacity .55).</span>"
        "<span>• Relative where the source is relative: “baseline”, “half”, “same”. Percentages where the source counts runs, with the run count in the key.</span>"
        "<span>• Bars grow once with transform when the chart is a third in view, 560ms on the out curve.</span>"
        "</div></div></div>"
    )
    body = (
        f'<div class="pg" style="{BOARD};gap:48px;min-height:4080px">'
        + intro("05 · DIAGRAMS", "A map of the path, then three systems you can step through.", "Set on ink, played one step at a time. FIG. 0 places the three systems on one agent's path; each form below draws one of them from its code, at the record width and at the compact width phones use. Press Play, or pick a step.")
        + principles + legend
        + block("FIG. 0 · THE PATH MAP (C17) · WIDE, AND UNDER 760PX OF FIGURE WIDTH", '<div style="display:grid;grid-template-columns:minmax(0,1fr) 358px;gap:24px;align-items:start">'
                f'<div class="ink fig" style="{INK};padding:32px">{map_fig(0)}</div><div class="ink fig" style="{INK};padding:16px">{map_fig_v(0)}</div></div>'
                f'<span style="font-size:15px;line-height:1.6;color:#3D4D56;max-width:72ch">A generic path, not a call graph: the three systems do not call each other. Mark 01 lights the request and the agent, 02 the tool call and the tools, 03 the whole path with its zone; then every part rests lit for a beat. Node sublines stay at compact width.</span>')
        + block("FORM 1 · FLOW · THE CODING AGENT", form_row("a", "ga", "FIG. 1 · INSIDE THE CODING AGENT", flow_html("ga"), FLOW_DESC, 6))
        + block("FORM 2 · BEFORE AND AFTER · THE HOSTED MCP SERVER", form_row("b", "gb", "FIG. 2 · THE HOSTED MCP SERVER", ba_html("gb"), BA_DESC, 3))
        + block("FORM 3 · LOOP · THE HARNESS", form_row("c", "gc", "FIG. 3 · INSIDE THE HARNESS", loop_html("gc"), LOOP_DESC, 6))
        + block("C14 · CHART", chart_spec)
        + f'<div style="display:flex;justify-content:space-between;gap:48px;font-size:15px;line-height:1.6;color:#3D4D56"><span style="max-width:64ch">On the site each figure rests with every step lit, plays once when 60% of it is in view, and returns to rest; the controls stay. Under reduced motion it never starts by itself. See M6 on board 04.</span><span style="font:400 12px {MONO};color:#56646C;white-space:nowrap">Evidence: resume, Mudita Studios (mudita-coding-agent)</span></div>'
        + "</div>"
    )
    js = (
        "class Component extends DCLogic {\n"
        "  constructor(props) {\n"
        "    super(props);\n"
        "    this.N = { a: 6, b: 3, c: 6 };\n"
        "    this.t = {};\n"
        "    this.obs = [];\n"
        "    this.state = { a: 6, ap: false, ad: false, b: 3, bp: false, bd: false, c: 6, cp: false, cd: false, rm: false };\n"
        "  }\n"
        + JS_PLAYER_METHODS
        + "  renderVals() {\n"
        "    const s = this.state;\n"
        + JS_HELPERS
        + f"    return {{\n"
        f"      a: player('a', 6, {J([n for n, _ in FLOW_NODES])}, {J(FLOW_CAPS)}, {J(FLOW_REST)}), ga: flow(s.a, s.ap),\n"
        f"      b: player('b', 3, {J(BA_STEPS)}, {J(BA_CAPS)}, {J(BA_REST)}), gb: ba(s.b, s.bp),\n"
        f"      c: player('c', 6, {J(LOOP_NODES)}, {J(LOOP_CAPS)}, {J(LOOP_REST)}), gc: loop(s.c, s.cp),\n"
        "      cs: { b1: 1, a1: 0.5, b2: 1, a2: 1, bo: 1, ao: 1 }\n"
        "    };\n"
        "  }\n"
        "}"
    )
    return doc("Diagram language", DIAG_CSS, body, js, props(1440, 4080))


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    open(out + "/Foundations.dc.html", "w").write(foundations())
    open(out + "/Components.dc.html", "w").write(components())
    open(out + "/Motion.dc.html", "w").write(motion())
    open(out + "/Diagrams.dc.html", "w").write(diagrams())
    print("ok")
