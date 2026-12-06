import json, os, sys
import system, screens, concept, homepage
out = sys.argv[1]
files = {
    "Main.dc.html": concept.main(), "Workflow.dc.html": concept.workflow(),
    "Foundations.dc.html": system.foundations(), "Components.dc.html": system.components(),
    "Motion.dc.html": system.motion(), "Diagrams.dc.html": system.diagrams(),
    "Home.dc.html": homepage.home(), "CaseStudy.dc.html": screens.case_study(),
    "Resume.dc.html": screens.resume(), "Mobile.dc.html": homepage.phone(),
}
# Boards from the rethink of 6 December 2026, kept in git history only
RETIRED = ["Rethink.dc.html", "OptionA.dc.html", "OptionB.dc.html", "OptionC.dc.html",
           "Directions.dc.html", "DirectionA.dc.html", "DirectionB.dc.html", "DirectionC.dc.html"]
for k, v in files.items():
    open(f"{out}/{k}", "w").write(v)
c = json.load(open(f"{out}/canvas.json"))
B = c["boards"]
for k in RETIRED:
    B.pop(k, None)
    if os.path.exists(f"{out}/{k}"):
        os.remove(f"{out}/{k}")
c["order"] = list(files)
lay = {
    "Main.dc.html": (0, 0, 1440, 2500), "Workflow.dc.html": (1520, 0, 1440, 2000),
    "Foundations.dc.html": (0, 2900, 1440, 2500), "Components.dc.html": (1520, 2900, 1440, 3840),
    "Motion.dc.html": (3040, 2900, 1440, 2600), "Diagrams.dc.html": (4560, 2900, 1440, 4080),
    "Home.dc.html": (0, 7400, 1440, homepage.HOME_H), "CaseStudy.dc.html": (1520, 7400, 1440, 2500),
    "Resume.dc.html": (3040, 7400, 1440, 1360), "Mobile.dc.html": (4560, 7400, 390, homepage.PHONE_H),
}
TITLES = {
    "Main.dc.html": "00 Concept: Systems, shown running",
    "Components.dc.html": "03 Components and states (C1 to C18)",
    "Diagrams.dc.html": "05 Diagram language: the map, three forms and a chart",
    "Home.dc.html": "06 Screen: Home, the map",
    "Mobile.dc.html": "09 Screen: Home on a phone",
}
for k, (x, y, w, h) in lay.items():
    B.setdefault(k, {}).update(x=x, y=y, w=w, h=h)
for k, t in TITLES.items():
    B[k]["title"] = t
for k in ["Home.dc.html", "CaseStudy.dc.html", "Resume.dc.html"]:
    B[k]["expand"] = "fill"
B["Foundations.dc.html"]["is_interactive"] = False
for k in ["Components.dc.html", "CaseStudy.dc.html"]:
    B[k]["is_interactive"] = True
for k in ["Home.dc.html", "Mobile.dc.html"]:
    B[k].pop("is_interactive", None)
c["notes"].pop("t4", None)
c["notes"]["t2"].update(y=2620)
c["notes"]["t3"].update(y=7120)
json.dump(c, open(f"{out}/canvas.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("built", len(files))
