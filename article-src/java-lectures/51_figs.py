import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "Only one thread at a time")
f.box(20, 80, 130, 50, "T2", "o", "BLOCKED").box(270, 24, 270, 160, "").text(405, 48, "synchronized: critical section", "x").box(340, 80, 130, 50, "T1", "k", "has the lock").box(590, 80, 110, 50, "outside", "a")
f.arrow(152, 105, 268, 105, "must wait", 0, -8).arrow(472, 105, 588, 105, "").text(565, 95, "gives it back", "x"); FIG["door"] = f.svg()
f = Fig(720, 250, "One object, one lock, for all its synchronized methods")
f.box(210, 14, 300, 200, "").text(360, 38, "object test", "x").box(230, 60, 120, 44, "m1()", "a").box(230, 116, 120, 44, "m2()", "a").box(390, 84, 100, 56, "lock", "k", "only one")
f.arrow(352, 82, 388, 100).arrow(352, 138, 388, 122)
f.box(20, 60, 110, 44, "T1", "a").box(590, 116, 110, 44, "T2", "o").arrow(132, 82, 228, 82, "is inside", 0, -8).arrow(588, 140, 352, 150)
f.text(360, 238, "T2 wants m2(), but the lock is with T1: it waits", "x"); FIG["one"] = f.svg()
