"""Shared parts of the v3 canvas boards: tokens, CSS, diagram forms, player logic.

Every board is generated from these pieces, so Home, the phone screen, the case
page and the Diagrams board draw the same figures with the same states.
"""

FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&amp;family=Geist+Mono:wght@400;500&amp;display=swap">'


def H(path):
    """A DC hole."""
    return "{{ " + path + " }}"


def T(s, **kw):
    """Fill @NAME@ placeholders."""
    for k, v in kw.items():
        s = s.replace("@" + k + "@", str(v))
    assert "@" not in s.replace("@media", "").replace("@keyframes", "").replace("@container", "").replace("@supports", ""), s[:200]
    return s


def _lines(body):
    """Break the markup at block boundaries so the files can be reviewed by line."""
    import re
    body = re.sub(r"(?<!^)(<(?:section|article|header|main|nav|aside|figure)\b)", "\n\\1", body)
    return re.sub(r"(</(?:section|article|header|nav|aside|figure)>)", "\\1\n", body).replace("\n\n", "\n")


def doc(title, css, body, js, props):
    assert len(css) <= 25, (title, len(css))
    assert "'" not in props
    return (
        "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{title}</title>\n<script src=\"./support.js\"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n{FONT}\n<style>\n"
        + "\n".join(css)
        + "\n</style>\n</helmet>\n"
        + _lines(body)
        + "\n</x-dc>\n<script type=\"text/x-dc\" data-dc-script data-props='"
        + props
        + "'>\n"
        + js
        + "\n</script>\n</body>\n</html>\n"
    )


# ---------------------------------------------------------------- tokens

C = dict(
    pearl="#F6F7F8", paper="#FFFFFF", warm="#ECEEF0", graphite="#14232C", soft="#3D4D56", muted="#56646C",
    hair="rgba(20,35,44,.12)", rule="rgba(20,35,44,.18)", strong="rgba(20,35,44,.28)",
    cobalt="#2855D8", cdark="#1F43AE", cpress="#18368F", wash="#E8EEFC", bright="#4C7DFF", clight="#9DB6FF", night="#16254A",
    live="#1F8A4C", livet="#197A42", liveink="#6FE3A1", before="#D9A55B", beforet="#8A5E0E",
    ink="#0E1A21", ink2="#16252E", ink3="#111F27", inkline="#2B3D47", inkedge="#3A4E59", rail="#55697A",
    inkmuted="#8FA1AB", inksoft="#C9D3D8", inktext="#E6ECEF", spec="#C2185B",
)

OUT = "cubic-bezier(.16,1,.3,1)"
STD = "cubic-bezier(.2,0,0,1)"
INOUT = "cubic-bezier(.45,0,.2,1)"

MONO = "'Geist Mono',monospace"
LABEL = f"font:500 12px/1.4 {MONO};letter-spacing:.08em"
MICRO = f"font:500 11px/1.4 {MONO};letter-spacing:.08em"

# ---------------------------------------------------------------- CSS lines (each is one helmet line)

CSS_BASE = "body{margin:0;background:#F6F7F8}*,*::before,*::after{box-sizing:border-box}a{color:inherit;text-decoration:none}button{font-family:inherit;cursor:pointer}"
CSS_PAGE = ".pg{container:page/inline-size;font-family:Geist,system-ui,sans-serif;color:#14232C;background:#F6F7F8;position:relative}.fig{container:fig/inline-size}"
CSS_FOCUS = ":focus-visible{outline:2px solid #2855D8;outline-offset:2px}.ink :focus-visible{outline-color:#4C7DFF}"
CSS_KEYS = "@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}@keyframes pulse{50%{opacity:.35}}@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
CSS_DASH = "@keyframes dr{to{background-position:12px 0}}@keyframes dl{to{background-position:-12px 0}}@keyframes dd{to{background-position:0 12px}}@keyframes du{to{background-position:0 -12px}}"
CSS_LIFT = f".rise{{animation:rise 560ms {OUT} backwards}}.lift{{transition:transform 200ms {STD},box-shadow 200ms {STD}}}.lift:hover{{transform:translateY(-3px);box-shadow:0 12px 32px -12px rgba(14,26,33,.28)}}"
CSS_ARW = f".arw{{display:inline-block;color:#56646C;transition:transform 200ms {STD},color 120ms {INOUT}}}.lift:hover .arw,.r8:hover .arw{{transform:translateX(4px);color:#1F43AE}}"
CSS_BTN = f".btn{{transition:background-color 120ms {INOUT},transform 80ms {STD}}}.btn:hover{{background-color:#1F43AE!important}}.btn:active{{transform:translateY(1px) scale(.98)}}.btnb:hover{{background-color:#9DB6FF!important}}"
CSS_CHIP = f".chip .cv{{transition:background-color 120ms {INOUT},border-color 120ms {INOUT}}}.chip:hover .cv{{background:#E8EEFC!important;border-color:#2855D8!important}}"
CSS_ROW = f".r8,.q,.ql{{transition:background-color 120ms {INOUT}}}.r8:hover,.q:hover{{background:#ECEEF0!important}}.r8:hover .tt{{color:#1F43AE}}.ql:hover{{background:#16252E!important}}"
CSS_CTL = f".ctl{{transition:background-color 120ms {INOUT}}}.ctl:hover{{background:#2B3D47!important}}.tl{{text-decoration:underline;text-decoration-color:rgba(20,35,44,.35);text-underline-offset:4px}}.tl:hover{{color:#1F43AE}}"
CSS_ND = f".nd{{position:relative;z-index:1;border:1px solid;border-radius:8px;padding:12px;display:flex;flex-direction:column;justify-content:center;gap:4px;min-height:64px;transition:background-color 320ms {INOUT},border-color 320ms {INOUT},color 320ms {INOUT},box-shadow 320ms {INOUT}}}"
CSS_ND2 = f".nd b{{font:600 15px/1.25 Geist,sans-serif}}.nd small{{font:400 11px/1.4 {MONO};transition:color 320ms {INOUT}}}.ml{{{MICRO};white-space:nowrap}}"
CSS_EDGE = ".eh{display:flex;align-items:center;height:10px;min-width:0}.ev{display:flex;flex-direction:column;align-items:center;height:100%}.eh .ln{flex:1;height:2px;background-size:12px 2px}.ev .ln{flex:1;width:2px;background-size:2px 12px}"
CSS_HEAD = ".hd{flex:none;width:0;height:0;border:5px solid transparent}.hr{border-right:0;border-left:7px solid currentColor}.hl{border-left:0;border-right:7px solid currentColor}.hdn{border-bottom:0;border-top:7px solid currentColor}.hup{border-top:0;border-bottom:7px solid currentColor}"
CSS_GRID = ".ff,.fl{display:grid;grid-template-columns:minmax(0,1fr) var(--g) minmax(0,1fr) var(--g) minmax(0,1fr);--g:48px;--r:64px}.ff{grid-template-rows:28px auto var(--r) auto}.fl{grid-template-rows:24px auto var(--r) auto 32px auto}"
CSS_COMPACT = "@container fig (max-width:479px){.ff,.fl{--g:24px;--r:48px}.nd{padding:8px;min-height:48px}.nd b{font-size:14px}.nd small:not(.k),.wide{display:none}}"
CSS_BAR = f".tr{{height:12px;border-radius:2px;background:#ECEEF0;overflow:hidden}}.br{{height:12px;border-radius:2px;transform-origin:left;transition:transform 560ms {OUT},opacity 120ms {INOUT}}}"
CSS_SPEC = f".spec{{position:absolute;z-index:5;top:-9px;left:12px;padding:2px 6px;border-radius:4px;background:#C2185B;color:#fff;{MICRO};white-space:nowrap;pointer-events:none}}"
CSS_REDUCE = "@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition-duration:120ms!important}}"

FIG_CSS = [CSS_ND, CSS_ND2, CSS_EDGE, CSS_HEAD, CSS_GRID, CSS_COMPACT]

# ---------------------------------------------------------------- content (words from src/content/site.ts)

FLOW_NODES = [
    ("Request", "Slack · Jira ticket"),
    ("Coding agent", "explores, codes, tests"),
    ("Second model", "reviews the diff"),
    ("Independent checks", "tests · browser · proof"),
    ("Draft pull request", "bot cannot merge"),
    ("Person reviews", "merges or replies"),
]
FLOW_DESC = "A request in Slack starts a coding agent in a sandbox with no credentials; a second model reviews its diff and can send it back; only the patch leaves; checks outside the agent's reach run before a draft pull request goes to a person, whose reply sends the work back."
FLOW_CAPS = [
    "A request arrives in Slack or Jira.",
    "The agent works in a fresh sandbox with no credentials, writing the change and its tests.",
    "A second model that did not write the code reviews the diff and can send it back.",
    "Only a patch leaves. The tests run again outside the sandbox, and pages load in a real browser.",
    "The checks pass and a draft pull request opens. The bot cannot merge.",
    "A person reviews. A reply in the same thread updates the same pull request.",
]
FLOW_REST = "A ticket in, a draft pull request out, checked outside the sandbox."

BA_DESC = "Before, an agent reached one server with an API key in the URL and an OAuth flow that was mis-wired and often failed. After, an agent signs in with Firecrawl OAuth to an account endpoint, or uses a keyless endpoint that needs no account."
BA_STEPS = ["Before", "Account endpoint", "Keyless endpoint"]
BA_CAPS = [
    "Before: the API key sat in the URL, and the OAuth flow was wired wrong, so sign-in failed a lot.",
    "After: one endpoint for accounts, signed in with Firecrawl OAuth.",
    "And one that needs no account, so an agent can start without signing up.",
]
BA_REST = "One server with the key in the URL, rebuilt as two endpoints: one for accounts, one that needs none."

LOOP_NODES = ["Pin the builds", "Run real agents", "Keep every trace", "Check, then judge", "Report findings", "Fix the product"]
LOOP_DESC = "A loop of six steps, pin the builds, run real agents, keep every trace, check then judge, report findings and fix the product, then back to the first step to re-test; new releases enter at the first step, and search checks without agents feed the findings."
LOOP_CAPS = [
    "Pin the candidate build and the published one: a new release, or a fix to re-test.",
    "Run Claude Code, Codex, Cursor and OpenCode in sandboxes set up like a user's.",
    "Keep every tool call, page read and answer, raw.",
    "Check the facts first, then judge the run.",
    "Report findings, with every quote checked against its run. Search checks without agents feed in here.",
    "Fix the docs, API, MCP server or website. The next run tests the fix.",
]
LOOP_REST = "Before a release shipped, real coding agents ran the candidate build against the published one, in a paired A/B test."

# Hero teaser: one system at a time, about six words a step.
HERO_CAPS = [
    ["A request arrives in Slack.", "The agent codes in a sandbox.", "A second model reviews the diff.", "Checks run outside the sandbox.", "A draft pull request opens.", "A person reviews it."],
    ["Before: the key sat in the URL.", "After: sign in with Firecrawl OAuth.", "Or start with no account."],
    ["Pin both builds.", "Run four real coding agents.", "Keep every trace.", "Check, then judge.", "Report the findings.", "Fix the product, then re-test."],
]
HERO_REST = ["A ticket in, a draft pull request out.", "Sign-in that works, half the tokens.", "Real agents test every release."]

# ---------------------------------------------------------------- figure markup

NODE = '<div class="nd" style="grid-column:@COL@;grid-row:@ROW@;border-color:{{ @P@.b }};background:{{ @P@.bg }};box-shadow:{{ @P@.sh }};color:{{ @P@.c }}">@IN@</div>'


def node(path, col, row, name, sub=None, extra=""):
    inner = f"<b>{name}</b>"
    if sub:
        inner += f'<small style="color:{H(path + ".sc")}">{sub}</small>'
    s = T(NODE, P=path, COL=col, ROW=row, IN=inner)
    if extra:
        s = s.replace('class="nd" style="', 'class="nd" style="' + extra)
    return s


def e_h(path, d, style=""):
    ln = f'<span class="ln" style="background:{H(path + ".bg")};animation:{H(path + ".an")}"></span>'
    hd = f'<span class="hd h{d}" style="color:{H(path + ".c")}"></span>'
    inner = ln + hd if d == "r" else hd + ln
    return f'<div class="eh" style="{style}">{inner}</div>'


def e_v(path, d, style=""):
    ln = f'<span class="ln" style="background:{H(path + ".bg")};animation:{H(path + ".an")}"></span>'
    hd = f'<span class="hd h{"dn" if d == "d" else "up"}" style="color:{H(path + ".c")}"></span>'
    inner = ln + hd if d == "d" else hd + ln
    return f'<div class="ev" style="{style}">{inner}</div>'


def flow_html(F):
    """The flow form: the coding agent. Three columns, a U-shaped path, a reply edge back into the sandbox."""
    N = FLOW_NODES
    pos = [(1, 2), (3, 2), (5, 2), (5, 4), (3, 4), (1, 4)]
    h = ['<div class="ff">']
    h.append('<div aria-hidden="true" style="grid-column:3/6;grid-row:1/3;margin:0 -8px -8px;border:1px dashed #3A4E59;border-radius:12px"></div>')
    h.append(f'<span class="ml" style="grid-column:3/6;grid-row:1;align-self:center;padding-left:4px;color:#8FA1AB">SANDBOX · NO KEYS</span>')
    for i, (n, sub) in enumerate(N):
        h.append(node(f"{F}.n{i}", pos[i][0], pos[i][1], n, sub))
    h.append(e_h(f"{F}.e0", "r", "grid-column:2;grid-row:2;align-self:center"))
    h.append(
        '<div style="grid-column:4;grid-row:2;align-self:center;display:flex;flex-direction:column;gap:8px">'
        + e_h(f"{F}.e1", "r") + e_h(f"{F}.e2", "l")
        + f'<span class="ml wide" style="text-align:center;color:{H(F + ".e2.lc")}">REVISE</span></div>'
    )
    h.append(
        '<div style="grid-column:5;grid-row:3;position:relative;display:flex;justify-content:center">'
        + e_v(f"{F}.e3", "d")
        + f'<span class="ml" style="position:absolute;right:calc(50% + 12px);top:50%;transform:translateY(-50%);color:{H(F + ".e3.lc")}">PATCH ONLY</span></div>'
    )
    h.append(
        '<div style="grid-column:4;grid-row:4;align-self:center;position:relative">'
        + e_h(f"{F}.e4", "l")
        + f'<span class="ml wide" style="position:absolute;left:0;right:0;bottom:16px;text-align:center;color:{H(F + ".e4.lc")}">PASS</span></div>'
    )
    h.append(e_h(f"{F}.e5", "l", "grid-column:2;grid-row:4;align-self:center"))
    c = H(F + ".e6.c")
    h.append(
        '<div aria-hidden="true" style="grid-column:1/4;grid-row:3;position:relative">'
        f'<span style="position:absolute;left:calc((100% - var(--g)) * .25 - 1px);width:calc((100% - var(--g)) * .5 + var(--g) + 2px);top:50%;bottom:0;border-left:2px solid {c};border-top:2px solid {c};transition:border-color 320ms {INOUT}"></span>'
        f'<span style="position:absolute;left:calc((100% - var(--g)) * .75 + var(--g) - 1px);top:6px;height:calc(50% - 4px);border-left:2px solid {c};transition:border-color 320ms {INOUT}"></span>'
        f'<span class="hd hup" style="position:absolute;left:calc((100% - var(--g)) * .75 + var(--g) - 5px);top:0;color:{c}"></span>'
        f'<span class="ml" style="position:absolute;left:calc((100% - var(--g)) * .25 + 12px);bottom:calc(50% + 6px);color:{H(F + ".e6.lc")}">REPLY<span class="wide"> · SAME PR</span></span>'
        "</div>"
    )
    h.append("</div>")
    return "".join(h)


def loop_html(F):
    """The loop form: the harness. Six stations clockwise, an entry, a re-test edge and a side input."""
    pos = [(1, 2), (3, 2), (5, 2), (5, 4), (3, 4), (1, 4)]
    h = ['<div class="fl">']
    h.append(f'<span class="ml" style="grid-column:1/4;grid-row:1;align-self:center;color:{H(F + ".entry")}">NEW RELEASES ↓</span>')
    for i, n in enumerate(LOOP_NODES):
        h.append(node(f"{F}.s{i}", pos[i][0], pos[i][1], n, str(i + 1)))
    h.append(e_h(f"{F}.e1", "r", "grid-column:2;grid-row:2;align-self:center"))
    h.append(e_h(f"{F}.e2", "r", "grid-column:4;grid-row:2;align-self:center"))
    h.append('<div style="grid-column:5;grid-row:3;display:flex;justify-content:center">' + e_v(f"{F}.e3", "d") + "</div>")
    h.append(e_h(f"{F}.e4", "l", "grid-column:4;grid-row:4;align-self:center"))
    h.append(e_h(f"{F}.e5", "l", "grid-column:2;grid-row:4;align-self:center"))
    h.append(
        '<div style="grid-column:1;grid-row:3;position:relative;display:flex;justify-content:center">'
        + e_v(f"{F}.e0", "u")
        + f'<span class="ml" style="position:absolute;left:calc(50% + 12px);top:50%;transform:translateY(-50%);color:{H(F + ".e0.lc")}">RE-TEST</span></div>'
    )
    h.append('<div style="grid-column:3;grid-row:5;display:flex;justify-content:center">' + e_v(f"{F}.es", "u") + "</div>")
    h.append(
        node(f"{F}.side", 3, 6, "Search checks, no agents", None, "border-style:dashed;min-height:40px;").replace(
            "<b>", '<b style="font-weight:500">'
        )
    )
    h.append("</div>")
    return "".join(h)


def ba_html(F):
    """The before-and-after form: the hosted MCP server. Both rows always show; emphasis moves."""
    agent = lambda p: (
        f'<div class="nd" style="flex:0 0 28%;border-color:{H(p + ".b")};background:{H(p + ".bg")};color:{H(p + ".c")}">'
        f'<b>Agent</b><small style="color:{H(p + ".sc")}">any client</small></div>'
    )
    ep = lambda p, name, sub: (
        f'<div class="nd" style="flex:0 0 64%;border-color:{H(p + ".b")};background:{H(p + ".bg")};box-shadow:{H(p + ".sh")};color:{H(p + ".c")}">'
        f'<b>{name}</b><small style="color:{H(p + ".sc")}">{sub}</small></div>'
    )
    before = (
        f'<div style="display:flex;flex-direction:column;gap:8px;opacity:{H(F + ".bo")};transition:opacity 320ms {INOUT}">'
        '<span class="ml" style="color:#D9A55B">BEFORE</span>'
        '<div style="display:flex;align-items:center">'
        + agent(F + ".ag")
        + '<div style="flex:1;position:relative;padding:0 4px">'
        '<div class="eh"><span class="ln" style="background:repeating-linear-gradient(90deg,#D9A55B 0 6px,transparent 6px 12px)"></span><span class="hd hr" style="color:#D9A55B"></span></div>'
        '<span class="ml wide" style="position:absolute;left:0;right:0;bottom:16px;text-align:center;color:#D9A55B">KEY IN URL</span></div>'
        f'<div class="nd" style="flex:0 0 42%;border-color:#D9A55B;background:#16252E;box-shadow:{H(F + ".sv")};color:#E6ECEF">'
        '<b>One server</b><small class="k" style="color:#D9A55B">✕ key in the URL</small><small class="k" style="color:#D9A55B">✕ OAuth mis-wired</small></div>'
        "</div></div>"
    )
    after = (
        f'<div style="display:flex;flex-direction:column;gap:8px;opacity:{H(F + ".ao")};transition:opacity 320ms {INOUT}">'
        '<span class="ml" style="color:#9DB6FF">AFTER</span>'
        '<div style="display:flex;align-items:center">'
        + agent(F + ".ag")
        + '<div style="flex:1;display:flex;flex-direction:column;gap:12px;padding-left:4px">'
        + '<div style="display:flex;align-items:center">' + e_h(F + ".e1", "r", "flex:1;padding-right:4px") + ep(F + ".a1", "Account endpoint", "Firecrawl OAuth") + "</div>"
        + '<div style="display:flex;align-items:center">' + e_h(F + ".e2", "r", "flex:1;padding-right:4px") + ep(F + ".a2", "Keyless endpoint", "no account needed") + "</div>"
        + "</div></div></div>"
    )
    return f'<div style="display:flex;flex-direction:column;gap:24px">{before}{after}</div>'


# ---------------------------------------------------------------- figure panel pieces

def player_controls(k, n):
    """Play/Pause, previous, next and step bars. 44px targets; bars wrap below on narrow panels."""
    return (
        '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;border-top:1px solid #2B3D47;padding-top:16px">'
        '<div style="display:flex;gap:8px">'
        f'<button type="button" class="ctl" onClick="{H(k + ".toggle")}" style="height:44px;min-width:88px;padding:0 16px;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font-size:14px;font-weight:500">{H(k + ".playLabel")}</button>'
        f'<button type="button" class="ctl" onClick="{H(k + ".prev")}" aria-label="Previous step" style="height:44px;width:44px;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font-size:15px">←</button>'
        f'<button type="button" class="ctl" onClick="{H(k + ".next")}" aria-label="Next step" style="height:44px;width:44px;border-radius:6px;border:1px solid #2B3D47;background:#16252E;color:#E6ECEF;font-size:15px">→</button>'
        "</div>"
        f'<div style="flex:1 1 264px;display:flex;gap:4px"><sc-for list="{H(k + ".bars")}" as="b" hint-placeholder-count="{n}">'
        f'<button type="button" onClick="{H("b.pick")}" aria-label="{H("b.aria")}" aria-current="{H("b.cur")}" style="flex:1;min-width:44px;height:44px;border:0;background:transparent;padding:0;display:flex;align-items:center">'
        f'<span style="display:block;width:100%;height:4px;border-radius:2px;background:{H("b.c")};transition:background-color 320ms {INOUT}"></span></button></sc-for></div>'
        "</div>"
    )


def status_dot(k):
    return (
        f'<span style="display:inline-flex;align-items:center;gap:8px;color:{H(k + ".dot")}">'
        f'<span style="width:8px;height:8px;border-radius:50%;background:{H(k + ".dot")};animation:{H(k + ".dotAn")}"></span>{H(k + ".status")}</span>'
    )


def record_panel(P, k, label, form_html, desc, extra_head="", n=None):
    """An ink figure panel with a player: one of FIG. 1 to 3."""
    return (
        '<div class="ink pnl" style="position:relative;background:#0E1A21;border-radius:12px;padding:32px;display:flex;flex-direction:column;gap:24px;color:#E6ECEF">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;{LABEL};color:#8FA1AB"><span>{label}</span>{extra_head or status_dot(k)}</div>'
        f'<div id="{P}-{k}" class="fig" role="img" aria-label="{desc}">{form_html}</div>'
        + player_controls(k, n or (3 if k == "f2" else 6))
        + f'<p aria-live="{H(k + ".live")}" style="margin:0;min-height:54px;font-size:17px;line-height:1.6;color:#E6ECEF"><span style="{MICRO};color:#8FA1AB;display:block;margin-bottom:4px">{H(k + ".stepLabel")}</span>{H(k + ".caption")}</p>'
        "</div>"
    )


def toggle_c11(k, on_ink=True):
    """C11: a two-state radiogroup. The thumb slides with transform only."""
    bg, line, thumb = ("#16252E", "#2B3D47", "#2B3D47") if on_ink else ("#ECEEF0", "#ECEEF0", "#FFFFFF")
    return (
        f'<div role="radiogroup" aria-label="Show the server before or after the rebuild" style="position:relative;display:flex;padding:4px;border-radius:8px;background:{bg};border:1px solid {line}">'
        f'<span aria-hidden="true" style="position:absolute;top:4px;bottom:4px;left:4px;width:calc(50% - 4px);border-radius:6px;background:{thumb};transform:{H(k + ".thumb")};transition:transform 320ms {OUT}"></span>'
        f'<button type="button" role="radio" aria-checked="{H(k + ".bChecked")}" onClick="{H(k + ".showBefore")}" style="position:relative;height:44px;width:88px;border:0;background:transparent;font-size:14px;font-weight:500;color:{H(k + ".bC")}">Before</button>'
        f'<button type="button" role="radio" aria-checked="{H(k + ".aChecked")}" onClick="{H(k + ".showAfter")}" style="position:relative;height:44px;width:88px;border:0;background:transparent;font-size:14px;font-weight:500;color:{H(k + ".aC")}">After</button>'
        "</div>"
    )


def chip(href, text, mark="●"):
    """C3: 32px visible, 44px target."""
    dot = f'<span style="color:#1F8A4C">{mark}</span>' if mark else ""
    return (
        f'<a href="{href}" class="chip" style="display:inline-flex;align-items:center;height:44px">'
        f'<span class="cv" style="display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 12px;border-radius:6px;border:1px solid rgba(20,35,44,.18);background:#fff;font:400 12px {MONO};color:#14232C;white-space:nowrap">{dot}{text} <span style="color:#56646C">↗</span></span></a>'
    )


def chart_mcp(P, k):
    """C14 for the MCP record: two bars per metric, before in amber, after in cobalt."""
    row = lambda key, bar, val, valc, op: (
        '<div style="display:grid;grid-template-columns:64px minmax(0,1fr) 72px;gap:16px;align-items:center">'
        f'<span style="{MICRO};color:#56646C">{key}</span>'
        f'<div class="tr"><div class="br" style="background:{bar[0]};transform:scaleX({H(k + "." + bar[1])});opacity:{H(k + "." + op)}"></div></div>'
        f'<span style="font:400 13px {MONO};color:{valc}">{val}</span></div>'
    )
    metric = lambda name, rows: (
        f'<div style="display:flex;flex-direction:column;gap:8px"><span style="font-size:15px;line-height:1.6">{name}</span>{rows}</div>'
    )
    return (
        f'<div id="{P}-ch2" style="position:relative;background:#fff;border:1px solid rgba(20,35,44,.12);border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:16px">'
        f'<span style="{LABEL};color:#56646C">PAIRED A/B TEST · RELATIVE TO THE PUBLISHED BUILD</span>'
        + metric("Tool-metadata tokens", row("BEFORE", ("#D9A55B", "b1"), "baseline", "#8A5E0E", "bo") + row("AFTER", ("#2855D8", "a1"), "half", "#1F43AE", "ao"))
        + metric("Task success", row("BEFORE", ("#D9A55B", "b2"), "baseline", "#8A5E0E", "bo") + row("AFTER", ("#2855D8", "a2"), "same", "#1F43AE", "ao"))
        + "</div>"
    )


def chart_two_prs(P, k):
    """C14 for the two pull-request measurements under the harness record."""
    row = lambda key, sc, val, valc="#14232C": (
        '<div style="display:grid;grid-template-columns:minmax(0,34%) minmax(0,1fr) 48px;gap:16px;align-items:center">'
        f'<span style="font-size:14px;line-height:1.5;color:#3D4D56">{key}</span>'
        f'<div class="tr"><div class="br" style="background:#2855D8;transform:scaleX({H(k + "." + sc)})"></div></div>'
        f'<span style="font:400 13px {MONO};color:{valc};text-align:right">{val}</span></div>'
    )
    group = lambda title, ch, rows: (
        '<div style="display:flex;flex-direction:column;gap:8px">'
        f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px"><span style="font-size:15px;line-height:1.6">{title}</span>{ch}</div>{rows}</div>'
    )
    return (
        f'<div id="{P}-ch3" style="position:relative;background:#fff;border:1px solid rgba(20,35,44,.12);border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:24px">'
        f'<span style="{LABEL};color:#56646C">MEASURED IN TWO PULL REQUESTS</span>'
        + group(
            "Agents that reached the new paper index",
            chip("https://github.com/firecrawl/skills/pull/10", "skills #10"),
            row("With the research-index skill, 48 runs", "r1", "100%") + row("Without it, 48 runs", "r2", "0%", "#56646C"),
        )
        + group(
            "Runs that used Firecrawl search, not the built-in one",
            chip("https://github.com/firecrawl/firecrawl-mcp-server/pull/240", "firecrawl-mcp-server #240"),
            row("Claude Code, 15 runs", "r3", "100%") + row("Codex, 15 runs", "r4", "67%"),
        )
        + "</div>"
    )


# ---------------------------------------------------------------- JS

JS_HELPERS = r"""
    const LIT = { b: '#3A4E59', bg: '#16252E', sh: 'none', c: '#C9D3D8', sc: '#8FA1AB' };
    const ACT = { b: '#4C7DFF', bg: '#16254A', sh: '0 0 0 4px rgba(76,125,255,.18)', c: '#FFFFFF', sc: '#9DB6FF' };
    const NEXT = { b: '#2B3D47', bg: '#111F27', sh: 'none', c: '#8FA1AB', sc: '#8FA1AB' };
    const at = (i, k, n) => (k >= n || i < k ? LIT : i === k ? ACT : NEXT);
    const ed = (j, k, n, d, on) => {
      if (k < n && j === k) {
        const h = d === 'r' || d === 'l';
        return on
          ? { c: '#4C7DFF', bg: 'repeating-linear-gradient(' + (h ? 90 : 180) + 'deg,#4C7DFF 0 6px,transparent 6px 12px)', an: 'd' + d + ' 1s linear infinite', lc: '#9DB6FF' }
          : { c: '#4C7DFF', bg: '#4C7DFF', an: 'none', lc: '#9DB6FF' };
      }
      const lit = k >= n || j < k;
      return { c: lit ? '#8FA1AB' : '#55697A', bg: lit ? '#8FA1AB' : '#55697A', an: 'none', lc: '#8FA1AB' };
    };
    const flow = (k, on) => {
      const o = {};
      for (let i = 0; i < 6; i++) o['n' + i] = at(i, k, 6);
      o.e0 = ed(1, k, 6, 'r', on); o.e1 = ed(2, k, 6, 'r', on); o.e2 = ed(2, k, 6, 'l', on);
      o.e3 = ed(3, k, 6, 'd', on); o.e4 = ed(4, k, 6, 'l', on); o.e5 = ed(5, k, 6, 'l', on); o.e6 = ed(5, k, 6, 'u', on);
      return o;
    };
    const loop = (k, on) => {
      const o = {};
      for (let i = 0; i < 6; i++) o['s' + i] = at(i, k, 6);
      o.e1 = ed(1, k, 6, 'r', on); o.e2 = ed(2, k, 6, 'r', on); o.e3 = ed(3, k, 6, 'd', on);
      o.e4 = ed(4, k, 6, 'l', on); o.e5 = ed(5, k, 6, 'l', on); o.e0 = ed(0, k, 6, 'u', on); o.es = ed(4, k, 6, 'u', on);
      o.side = k >= 6 || k >= 4 ? LIT : NEXT;
      o.entry = k === 0 ? '#9DB6FF' : '#8FA1AB';
      return o;
    };
    const ba = (k, on) => ({
      bo: k === 0 ? 1 : 0.7, ao: k === 0 ? 0.7 : 1, ag: LIT,
      sv: k === 0 ? '0 0 0 4px rgba(217,165,91,.18)' : 'none',
      a1: k === 1 ? ACT : k >= 2 ? LIT : NEXT, a2: k === 2 ? ACT : k >= 3 ? LIT : NEXT,
      e1: ed(1, k, 3, 'r', on), e2: ed(2, k, 3, 'r', on)
    });
    const bars = (k, n) => Array.from({ length: n }, (_, i) => (k >= n || i < k ? '#8FA1AB' : i === k ? '#4C7DFF' : '#55697A'));
    const player = (key, n, names, caps, rest) => {
      const st = this.state, k = st[key], on = st[key + 'p'];
      return {
        playLabel: on ? 'Pause' : 'Play',
        toggle: () => (this.state[key + 'p'] ? this.stop(key) : this.play(key)),
        prev: () => this.go(key, k >= n ? n - 1 : Math.max(0, k - 1)),
        next: () => this.go(key, k >= n ? 0 : Math.min(n, k + 1)),
        bars: bars(k, n).map((c, i) => ({ c, pick: () => this.go(key, i), aria: 'Step ' + (i + 1) + ' of ' + n + ': ' + names[i], cur: k === i ? 'step' : 'false' })),
        stepLabel: k >= n ? 'AT REST · EVERY STEP SHOWN' : 'STEP ' + (k + 1) + ' OF ' + n,
        caption: k >= n ? rest : caps[k],
        live: on ? 'off' : 'polite',
        status: on ? 'PLAYING' : k >= n ? 'AT REST' : 'PAUSED',
        dot: on ? '#6FE3A1' : '#8FA1AB',
        dotAn: on ? 'pulse 2s ease-in-out infinite' : 'none'
      };
    };
"""

JS_PLAYER_METHODS = r"""
  play(k) {
    const n = this.N[k], cur = this.state[k];
    clearInterval(this.t[k]);
    this.setState({ [k + 'p']: true, [k + 'd']: true, [k]: cur >= n ? 0 : cur });
    this.t[k] = setInterval(() => this.adv(k), 3000);
  }
  stop(k) { clearInterval(this.t[k]); this.setState({ [k + 'p']: false }); }
  adv(k) {
    if (document.hidden) return;
    const n = this.N[k], cur = this.state[k];
    if (cur >= n - 1) { clearInterval(this.t[k]); this.setState({ [k]: n, [k + 'p']: false }); }
    else this.setState({ [k]: cur + 1 });
  }
  go(k, i) { clearInterval(this.t[k]); this.setState({ [k]: i, [k + 'p']: false, [k + 'd']: true }); }
  autoOnce(k) {
    const s = this.state;
    if (s.rm || s[k + 'd'] || s[k + 'p']) return;
    this.play(k);
  }
  observe(id, th, cb) {
    const el = typeof document !== 'undefined' && document.getElementById(id);
    if (!el || typeof IntersectionObserver === 'undefined') return false;
    const o = new IntersectionObserver((es) => es.forEach((e) => cb(e.intersectionRatio)), { threshold: [0, th, 1] });
    o.observe(el);
    this.obs.push(o);
    return true;
  }
  componentWillUnmount() {
    Object.keys(this.t).forEach((k) => clearInterval(this.t[k]));
    this.obs.forEach((o) => o.disconnect());
  }
"""

JS_REDUCED = "const rm = !!(typeof window !== 'undefined' && window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);"
