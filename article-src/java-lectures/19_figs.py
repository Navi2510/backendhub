import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "Four kinds of nested classes")
f.box(280, 12, 160, 50, "nested class", "k")
for k, (t, s) in enumerate((("static nested", "static class in a class"), ("inner", "class in a class"), ("local", "class in a method"), ("anonymous", "class with no name"))): f.box(8 + k * 179, 135, 166, 60, t, "a", s).arrow(310 + k * 33, 62, 91 + k * 179, 133)
FIG["kinds"] = f.svg()
f = Fig(720, 220, "The inner object keeps a reference to its outer object")
f.frame(20, 15, 190, 190, "stack").frame(330, 15, 370, 190, "heap")
f.box(55, 52, 120, 46, "outer", "k").box(55, 132, 120, 46, "inner", "k").box(400, 50, 210, 54, "Outer object", "a", "x = 10").box(400, 134, 210, 54, "Inner object", "a", "x = 20")
f.arrow(175, 75, 398, 77).arrow(175, 155, 398, 161).arrow(505, 134, 505, 106, "Outer.this", 45, 4); FIG["mem"] = f.svg()
f = Fig(720, 210, "The local object gets its own copy of y")
f.frame(20, 15, 260, 180, "stack: make()").frame(400, 15, 300, 180, "heap")
f.box(60, 75, 180, 60, "y = 10", "o", "gone after return").box(440, 65, 220, 80, "Local object", "a", "copy: y = 10").arrow(240, 105, 438, 105, "copy", 0, -6); FIG["copy"] = f.svg()
