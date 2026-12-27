import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "All the students share one static college")
for k, (a, b) in enumerate((("Aditya", "101"), ("Rohit", "102"), ("Mohan", "103"))): f.box(20 + k * 240, 25, 200, 66, a, "a", f"s{k+1}: name, rollNo {b}").arrow(120 + k * 240, 91, 300 + k * 60, 163)
f.box(240, 165, 240, 60, "college = IIT Guwahati", "k", "static, only one"); FIG["static"] = f.svg()
f = Fig(720, 180, "The static block runs once, before any object")
for k, (t, s, y) in enumerate((("class is loaded", "on first use", ""), ("static block", "only once", "k"), ("constructor", "for s1", "a"), ("constructor", "for s2", "a"))):
    f.box(10 + k * 180, 60, 160, 60, t, y, s)
    if k < 3: f.arrow(170 + k * 180, 90, 188 + k * 180, 90)
FIG["block"] = f.svg()
