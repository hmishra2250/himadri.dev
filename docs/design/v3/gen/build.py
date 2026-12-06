import json, sys
import home, system, screens, concept, directions
out = sys.argv[1]
files = {
    "Main.dc.html": concept.main(), "Workflow.dc.html": concept.workflow(),
    "Foundations.dc.html": system.foundations(), "Components.dc.html": system.components(),
    "Motion.dc.html": system.motion(), "Diagrams.dc.html": system.diagrams(),
    "CaseStudy.dc.html": screens.case_study(), "Resume.dc.html": screens.resume(),
    "DirectionA.dc.html": directions.option_a(), "DirectionB.dc.html": directions.option_b(),
    "DirectionC.dc.html": directions.option_c(), "Directions.dc.html": directions.overview(),
}
RETIRED = ["Home.dc.html", "Mobile.dc.html", "Rethink.dc.html", "OptionA.dc.html", "OptionB.dc.html", "OptionC.dc.html"]
for k, v in files.items():
    open(f"{out}/{k}", "w").write(v)
c = json.load(open(f"{out}/canvas.json"))
B = c["boards"]
import os
for k in RETIRED:
    B.pop(k, None)
    if k in c["order"]:
        c["order"].remove(k)
    if os.path.exists(f"{out}/{k}"):
        os.remove(f"{out}/{k}")
lay = {
    "Main.dc.html": (0, 0, 1440, 2500), "Workflow.dc.html": (1520, 0, 1440, 2000),
    "Foundations.dc.html": (0, 2900, 1440, 2500), "Components.dc.html": (1520, 2900, 1440, 3400),
    "Motion.dc.html": (3040, 2900, 1440, 2600), "Diagrams.dc.html": (4560, 2900, 1440, 3300),
    "CaseStudy.dc.html": (0, 6800, 1440, 2500), "Resume.dc.html": (1520, 6800, 1440, 1360),
    "Directions.dc.html": (6080, 0, 1440, 1810), "DirectionA.dc.html": (6080, 2210, 1440, 5800),
    "DirectionB.dc.html": (7600, 2210, 1440, 5420), "DirectionC.dc.html": (9120, 2210, 1440, 4770),
}
TITLES = {
    "Directions.dc.html": "10 Home from scratch: three directions",
    "DirectionA.dc.html": "10A Direction A: The index",
    "DirectionB.dc.html": "10B Direction B: The map (recommended)",
    "DirectionC.dc.html": "10C Direction C: One screen each",
}
for k, t in TITLES.items():
    c["boards"].setdefault(k, {}).update(title=t, expand="fill")
    if k not in c["order"]:
        c["order"].append(k)
c["notes"]["t4"] = {"x": 6080, "y": -300, "text": "Home from scratch: three directions", "kind": "title1", "maxW": 4480}
for k, (x, y, w, h) in lay.items():
    B[k].update(x=x, y=y, w=w, h=h)
B["Foundations.dc.html"]["is_interactive"] = False
B["Components.dc.html"]["is_interactive"] = True
B["CaseStudy.dc.html"]["is_interactive"] = True
B["Main.dc.html"]["title"] = "00 Concept: Systems, shown running"
B["Components.dc.html"]["title"] = "03 Components and states (C1 to C16)"
B["Diagrams.dc.html"]["title"] = "05 Diagram language: three forms and a chart"
c["notes"]["t2"].update(y=2620)
c["notes"]["t3"].update(y=6520)
json.dump(c, open(f"{out}/canvas.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("built", len(files))
