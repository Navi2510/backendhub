import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "A stream pipeline has three parts")
for k, (t, s) in enumerate((("source", "list.stream()"), ("filter", "intermediate"), ("map", "intermediate"), ("toList", "terminal"))):
    f.box(15 + k * 180, 50, 150, 66, t, "k" if k in (0, 3) else "a", s)
    if k: f.arrow(166 + (k - 1) * 180, 83, 193 + (k - 1) * 180, 83)
f.text(360, 145, "like water that runs through a pipe with filters", "x"); FIG["pipe"] = f.svg()
f = Fig(720, 240, "Vertical: each element goes all the way before the next one starts")
for k, (v, a, b) in enumerate(((5, "stopped", ""), (12, "12", "24"), (7, "stopped", ""), (20, "20", "40"))):
    x = 60 + k * 170
    f.box(x, 14, 90, 40, str(v), "a").box(x, 90, 90, 40, a, "o" if a == "stopped" else "a").arrow(x + 45, 54, x + 45, 88)
    if b: f.box(x, 170, 90, 40, b, "k").arrow(x + 45, 130, x + 45, 168)
f.text(695, 114, "filter", "x").text(695, 194, "map", "x"); FIG["vert"] = f.svg()
