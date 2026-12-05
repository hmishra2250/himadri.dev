import json, sys
import home, system, screens, concept
out = sys.argv[1]
files = {
    "Main.dc.html": concept.main(), "Workflow.dc.html": concept.workflow(),
    "Foundations.dc.html": system.foundations(), "Components.dc.html": system.components(),
    "Motion.dc.html": system.motion(), "Diagrams.dc.html": system.diagrams(),
    "Home.dc.html": home.build("h06", 1440, 6600, 790, "FOLD · 1440 × 790", "Home"),
    "CaseStudy.dc.html": screens.case_study(), "Resume.dc.html": screens.resume(),
    "Mobile.dc.html": home.build("h09", 390, 12400, 700, "FOLD · 390 × 700", "Home on a phone"),
}
for k, v in files.items():
    open(f"{out}/{k}", "w").write(v)
c = json.load(open(f"{out}/canvas.json"))
B = c["boards"]
lay = {
    "Main.dc.html": (0, 0, 1440, 2500), "Workflow.dc.html": (1520, 0, 1440, 2000),
    "Foundations.dc.html": (0, 2900, 1440, 2500), "Components.dc.html": (1520, 2900, 1440, 3400),
    "Motion.dc.html": (3040, 2900, 1440, 2600), "Diagrams.dc.html": (4560, 2900, 1440, 3300),
    "Home.dc.html": (0, 6800, 1440, 6600), "CaseStudy.dc.html": (1520, 6800, 1440, 2500),
    "Resume.dc.html": (3040, 6800, 1440, 1360), "Mobile.dc.html": (4560, 6800, 390, 12400),
}
for k, (x, y, w, h) in lay.items():
    B[k].update(x=x, y=y, w=w, h=h)
B["Foundations.dc.html"]["is_interactive"] = False
B["Components.dc.html"]["is_interactive"] = True
B["Mobile.dc.html"]["is_interactive"] = True
B["CaseStudy.dc.html"]["is_interactive"] = True
B["Main.dc.html"]["title"] = "00 Concept: Systems, shown running"
B["Components.dc.html"]["title"] = "03 Components and states (C1 to C16)"
B["Diagrams.dc.html"]["title"] = "05 Diagram language: three forms and a chart"
c["notes"]["t2"].update(y=2620)
c["notes"]["t3"].update(y=6520)
json.dump(c, open(f"{out}/canvas.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("built", len(files))
