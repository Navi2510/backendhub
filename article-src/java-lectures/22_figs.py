import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 240, "Every class ends up under Object")
f.box(285, 10, 150, 50, "Object", "k").box(60, 100, 130, 48, "String", "a").box(295, 100, 130, 48, "Human", "a").box(530, 100, 130, 48, "Integer", "a").box(295, 185, 130, 48, "Student", "a").arrow(125, 100, 300, 62).arrow(360, 100, 360, 62).arrow(595, 100, 420, 62).arrow(360, 185, 360, 150); FIG["root"] = f.svg()
f = Fig(720, 210, "Equal objects must have equal hash codes but the reverse is not promised")
f.box(40, 30, 200, 60, "s1.equals(s2)", "k", "true").box(440, 30, 240, 60, "same hashCode", "a", "must be").arrow(240, 60, 438, 60, "always", 0, -8)
f.box(40, 125, 200, 60, "same hashCode", "a").box(440, 125, 240, 60, "equal objects", "o", "maybe, maybe not").arrow(240, 155, 438, 155, "no promise", 0, -8); FIG["rule"] = f.svg()
