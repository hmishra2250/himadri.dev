"""00 Concept and 01 Workflow, on the same scale as the rest of the system."""
import json
from common import *
from system import BOARD, KICK, SUB, NOTE, BH1, LEAD, CARD, intro, props, STATIC_JS

J = lambda x: json.dumps(x, ensure_ascii=False)
H2 = "margin:0;font-size:40px;line-height:1.08;letter-spacing:-.03em;font-weight:600"
TITLE = "font-size:20px;line-height:1.25;letter-spacing:-.015em;font-weight:600"
P = "margin:0;font-size:17px;line-height:1.6;color:#3D4D56"


def table(head, rows, first_w=200):
    hd = (
        f'<div style="display:grid;grid-template-columns:{first_w}px repeat({len(head) - 1},minmax(0,1fr));gap:16px;padding:12px 0;{MICRO};color:#56646C;border-bottom:1px solid rgba(20,35,44,.28)">'
        + "".join(f"<span>{h}</span>" for h in head) + "</div>"
    )
    body = "".join(
        f'<div style="display:grid;grid-template-columns:{first_w}px repeat({len(r) - 1},minmax(0,1fr));gap:16px;padding:16px 0;border-bottom:1px solid rgba(20,35,44,.18);font-size:15px;line-height:1.6">'
        f'<b style="font-weight:500">{r[0]}</b>'
        + "".join(f'<span style="color:{"#56646C" if (len(r) == 3 and i == 0) else "#3D4D56"}">{c}</span>' for i, c in enumerate(r[1:]))
        + "</div>"
        for r in rows
    )
    return f'<div style="display:flex;flex-direction:column">{hd}{body}</div>'


# ======================================================================= 00 Concept


def main():
    top = (
        f'<div style="display:flex;justify-content:space-between;align-items:center;{LABEL};color:#56646C">'
        '<div style="display:flex;align-items:center;gap:12px"><span style="width:32px;height:32px;border-radius:6px;background:#14232C;color:#fff;display:flex;align-items:center;justify-content:center;font:600 12px Geist,sans-serif">HM</span><span>HIMADRI.DEV · DESIGN SYSTEM V3 · CONCEPT</span></div>'
        "<span>DRAFT · REVISED 6 DEC 2026</span></div>"
    )
    fig = (
        '<div class="ink" style="background:#0E1A21;border-radius:12px;padding:32px;display:flex;flex-direction:column;gap:16px;color:#E6ECEF">'
        f'<div style="display:flex;justify-content:space-between;{LABEL};color:#8FA1AB"><span>FIG. 0 · THE CODING AGENT</span><span>AT REST</span></div>'
        f'<div class="fig" role="img" aria-label="{FLOW_DESC}">{flow_html("g")}</div>'
        '<p style="margin:0;font-size:15px;line-height:1.6;color:#E6ECEF">Every figure rests like this, with every step lit, and plays one step every 3 seconds. Forms in 05, timing in 04.</p>'
        "</div>"
    )
    hero = (
        '<div style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:64px;align-items:end">'
        '<div style="display:flex;flex-direction:column;gap:24px">'
        f'<div style="{KICK}">00 · THE IDEA</div><h1 style="{BH1}">Systems,<br>shown running.</h1>'
        '<p style="margin:0;font-size:21px;line-height:1.5;color:#3D4D56;max-width:40ch">The site should work like the things Himadri builds. A visitor sees how each system is wired, steps a request through it, and opens the pull request behind any claim.</p>'
        "</div>" + fig + "</div>"
    )
    why = (
        '<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:64px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><div style="{KICK}">01 · WHY V2 FALLS SHORT</div><h2 style="{H2}">It reads like a document about a product engineer.</h2></div>'
        '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:1px solid rgba(20,35,44,.18)">'
        + "".join(
            f'<div style="padding:24px {"24px 24px 0" if i % 2 == 0 else "0 24px 24px"};border-bottom:1px solid rgba(20,35,44,.18);{"" if i % 2 == 0 else "border-left:1px solid rgba(20,35,44,.18)"}"><b style="font-weight:600;font-size:17px">{t}</b><div style="font-size:15px;line-height:1.6;color:#3D4D56;margin-top:8px">{d}</div></div>'
            for i, (t, d) in enumerate([
                ("Every block weighs the same.", "Hero, records, rows and lists share one size and one rhythm, so nothing pulls the eye to the strongest work."),
                ("The diagrams sit still.", "Small grey figures for systems that are all about flow. You cannot see what happens first, or what gets sent back."),
                ("No feedback when you touch it.", "No hover lift and no state change. A site about interactive systems feels like a printout."),
                ("The background is buried.", "Agents, search, computer vision and hardware projects show up as plain lists at the bottom of the page."),
            ])
        )
        + "</div></div>"
    )
    pr = lambda n, t, d: (
        f'<div style="{CARD};gap:12px"><span style="font:400 12px {MONO};color:#56646C">{n}</span><h3 style="margin:0;font-size:24px;line-height:1.25;letter-spacing:-.02em;font-weight:600">{t}</h3>'
        f'<p style="margin:0;font-size:15px;line-height:1.6;color:#3D4D56">{d}</p></div>'
    )
    principles = (
        '<div style="display:flex;flex-direction:column;gap:24px">'
        f'<div style="{KICK}">02 · THREE PRINCIPLES</div>'
        '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px">'
        + pr("P1", "Show it running", "Diagrams are drawn from the code. Each rests with every step lit, plays once when it comes into view, one step every 3 seconds, and has Play, previous, next and step bars. Only the hero figure loops, and it can be paused.")
        + pr("P2", "Evidence at every step", "Each claim carries an evidence chip: the pull request, the repository or the resume line. One click, no hunting.")
        + pr("P3", "Depth, then background", "Three systems first, in depth. Then the background: a timeline drawn to scale and six capability tiles, each lighting the years it covers.")
        + "</div></div>"
    )
    changes = (
        '<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:64px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><div style="{KICK}">03 · WHAT CHANGES</div><h2 style="{H2}">Keep the identity, replace the mechanics.</h2>'
        f'<p style="margin:0;font-size:15px;line-height:1.6;color:#3D4D56">Cobalt, one left edge, mono labels and the proof model stay. Type, depth, motion and figures are new. Four AGENTS.md rules change with it.</p></div>'
        + table(["AREA", "V2 TODAY", "V3"], [
            ("Type", "IBM Plex Sans 400 headings", "Geist 600, tight tracking; Geist Mono for data. Eleven sizes."),
            ("Surfaces", "Pearl only, light only", "Pearl for reading, ink panels for systems"),
            ("Corners, depth", "Square, no shadows", "Radii 2 to 12; one elevation, on hover"),
            ("Motion", "Colour fades only", "Hover lift, three mark entrances, figures that play step by step; one autoplay, the map in the hero"),
            ("Layout", "One 1080px column of rows", "1200px, 12 columns; a map of the three systems, then a record for each"),
            ("Pages", "Home and resume", "Home and resume; three case pages proposed"),
        ], 160)
        + "</div>"
    )
    review = (
        '<div style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:64px">'
        f'<div style="display:flex;flex-direction:column;gap:12px"><div style="{KICK}">04 · AFTER THE REVIEW</div><h2 style="{H2}">One system, used everywhere.</h2></div>'
        '<div style="display:flex;flex-direction:column;gap:12px;font-size:15px;line-height:1.6;color:#3D4D56">'
        + "".join(f"<span>• {t}</span>" for t in [
            "One play model for every figure (04, M6). One autoplay, in the hero, with a Pause button.",
            "Only transform, opacity and colour animate, with two named exceptions.",
            "Every structure Home uses is defined: C13 record, C14 chart, C15 timeline, C16 identity, and all three diagram forms in 05.",
            "Contrast checked on ink; every control is a 44px target; figures carry text alternatives and live captions.",
            "Boards 06 to 09 are generated from the same parts, so the phone board is the Home markup at 390.",
        ])
        + "</div></div>"
    )
    nav = (
        '<div style="display:flex;flex-direction:column;gap:24px">'
        f'<div style="{KICK}">05 · ON THIS CANVAS</div>'
        '<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;font-size:15px">'
        + "".join(
            f'<a href="{h}" class="lift" style="display:flex;flex-direction:column;gap:8px;padding:16px;border:1px solid rgba(20,35,44,.12);border-radius:12px;background:#fff;color:#14232C"><span style="font:400 11px {MONO};color:#56646C">{n}</span>{t} <span class="arw">→</span></a>'
            for n, t, h in [("01", "Workflow and IA", "Workflow.dc.html"), ("02 TO 03", "Tokens and components", "Foundations.dc.html"), ("04 TO 05", "Motion and diagrams", "Motion.dc.html"), ("06 TO 08", "Home, case, resume", "Home.dc.html"), ("09", "On a phone", "Mobile.dc.html")]
        )
        + "</div></div>"
    )
    body = f'<div class="pg" style="{BOARD};gap:96px;min-height:2500px">' + top + hero + why + principles + changes + review + nav + "</div>"
    js = (
        "class Component extends DCLogic {\n"
        "  renderVals() {\n"
        + JS_HELPERS
        + "    return { g: flow(6, false) };\n"
        "  }\n"
        "}"
    )
    css = [CSS_BASE, CSS_PAGE, CSS_FOCUS, CSS_LIFT, CSS_ARW] + FIG_CSS
    return doc("Concept: Systems, shown running", css, body, js, props(1440, 2500))


# ======================================================================= 01 Workflow


def workflow():
    visitor = lambda who, time, title, text, served: (
        f'<div style="{CARD};gap:12px">'
        f'<div style="display:flex;justify-content:space-between;{LABEL};color:#56646C"><span>{who}</span><span>{time}</span></div>'
        f'<h3 style="margin:0;{TITLE}">{title}</h3><p style="margin:0;font-size:15px;line-height:1.6;color:#3D4D56">{text}</p>'
        f'<div style="{LABEL};color:#1F43AE;border-top:1px solid rgba(20,35,44,.12);padding-top:12px">SERVED BY · {served}</div></div>'
    )
    step = lambda when, t, d, active=False: (
        f'<div style="flex:1;background:{"#16254A" if active else "#16252E"};color:#E6ECEF;border:1px solid {"#4C7DFF" if active else "#3A4E59"};border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:8px">'
        f'<span style="font:400 11px {MONO};color:{"#9DB6FF" if active else "#8FA1AB"}">{when}</span><b style="{TITLE}">{t}</b><span style="font-size:14px;line-height:1.5;color:{"#E6ECEF" if active else "#C9D3D8"}">{d}</span></div>'
    )
    arr = '<div aria-hidden="true" style="display:flex;align-items:center;color:#8FA1AB">→</div>'
    journey = (
        '<div style="display:flex;flex-direction:column;gap:16px">'
        f'<div style="{KICK}">THE JOURNEY</div>'
        '<div class="ink" style="background:#0E1A21;border-radius:12px;padding:24px;display:flex;align-items:stretch;gap:8px">'
        + step("0 TO 5 S", "Land", "Name, statement, portrait. Text paints first; nothing waits on motion.") + arr
        + step("5 TO 30 S", "Scan", "The statement, the map and its three marks above the fold.") + arr
        + step("30 S TO 2 MIN", "Watch it run", "A record's figure plays once as it comes into view. The peak of the visit.", True) + arr
        + step("2 TO 5 MIN", "Verify", "Evidence chips open the pull request, repository or resume line.") + arr
        + step("THE END", "Go further", "Resume, Agent Experience, GitHub, LinkedIn, X.")
        + "</div></div>"
    )
    tree = [
        ("/", "home", None),
        ("├ hero · statement, one line, FIG. 0 map, 3 marks", None, 1),
        ("├ 01 selected work · 3 records with figures, also", None, 1),
        ("├ 02 background · timeline to scale, 6 tiles", None, 1),
        ("├ 03 writing · Agent Experience, 3 guides", None, 1),
        ("├ 04 on the side · 3 projects", None, 1),
        ("└ closing · resume, Agent Experience, GitHub, LinkedIn, X", None, 1),
    ]
    sitemap = (
        '<div style="display:flex;flex-direction:column;gap:16px">'
        f'<div style="{KICK}">SITE MAP</div>'
        f'<div style="{CARD};gap:0;font:400 14px/2 {MONO};color:#14232C">'
        '<div><b style="font-weight:500">/</b> <span style="color:#56646C">home</span></div>'
        + "".join(f'<div style="padding-left:24px;color:#3D4D56">{t}</div>' for t, _, _ in tree[1:])
        + '<div style="margin-top:8px"><b style="font-weight:500">/resume</b> <span style="color:#56646C">one page, CV beside it</span></div>'
        + "".join(f'<div style="margin-top:{8 if i == 0 else 0}px"><b style="font-weight:500">/work/{p}</b> <span style="color:#56646C">proposed</span></div>' for i, p in enumerate(["coding-agent", "hosted-mcp", "harness"]))
        + "</div>"
        f'<p style="{NOTE}">Case pages are proposed, not part of this version: they would bring /work back as three real pages. Until then the records on Home carry each system, and /work, /notes, /about and /contact keep redirecting.</p>'
        "</div>"
    )
    psych = (
        '<div style="display:flex;flex-direction:column;gap:16px">'
        f'<div style="{KICK}">PSYCHOLOGY, APPLIED</div>'
        + table(["PRINCIPLE", "RULE ON THE SITE"], [
            ("First impression", "Judged in about 50 ms. The first screen fits 1440 by 790 with one clear statement, and paints without layout shift."),
            ("Serial position", "Readers remember the first and last items. The coding agent leads; the page ends on the closing block, not a footer of noise."),
            ("Von Restorff", "One cobalt element per view: the active step of a figure, the one filled button, the selected map mark. The HM mark and the scroll bar are graphite."),
            ("Hick's law", "One primary action in the hero. Three marks on one map, not six cards. The header carries three anchors and Resume; the places to go further sit in the closing block."),
            ("Peak-end rule", "A figure playing is the peak; the closing block (resume and links on ink) is a deliberate end."),
            ("Goal gradient", "A 2px graphite bar under the header fills with scroll depth, so the end of the page always feels close."),
            ("Reading pace", "A caption stays at least 3 seconds. Hero captions run about six words, so each is read before the step changes, and any figure can be paused."),
            ("Doherty threshold", "Every hover answers within 120 ms; nothing a visitor reads waits on motion."),
            ("Credibility", "Specifics beat adjectives: numbers with what was measured, and a link beside every claim."),
            ("Fitts's law", "Whole marks and cards are targets; every control is at least 44 px, chips and step bars included."),
        ], 200)
        + "</div>"
    )
    body = (
        f'<div class="pg" style="{BOARD};gap:64px;min-height:2000px">'
        + intro("01 · WORKFLOW", "Who comes, what they need, and in what order.", "Three kinds of visitor, one page that serves all three. The first screen answers the 30-second question; everything below rewards the reader who stays.")
        + '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px">'
        + visitor("VISITOR A", "30 SECONDS", "Founder or engineering lead", "Wants to know what Himadri builds and whether it is real. Reads the h1, the map and its three marks, then leaves or opens one.", "HERO, MAP MARKS")
        + visitor("VISITOR B", "5 MINUTES", "Engineer checking the depth", "Wants to see how a system works and judge the decisions. Steps through a figure, reads the record, opens the pull requests.", "FIGURES, RECORDS, PULL REQUESTS")
        + visitor("VISITOR C", "2 CLICKS", "Someone who needs the resume", "Wants the PDF and the timeline. The header Resume button is on every screen; the page opens on the one-pager with the download.", "HEADER, /RESUME")
        + "</div>"
        + journey
        + '<div style="display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px">' + sitemap + psych + "</div>"
        + "</div>"
    )
    return doc("Workflow, IA and psychology", [CSS_BASE, CSS_PAGE, CSS_FOCUS], body, STATIC_JS, props(1440, 2000))


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    open(out + "/Main.dc.html", "w").write(main())
    open(out + "/Workflow.dc.html", "w").write(workflow())
    print("ok")
