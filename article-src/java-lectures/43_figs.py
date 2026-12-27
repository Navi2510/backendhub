import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "Two families of problems")
f.box(270, 10, 180, 42, "Problem", "a").box(80, 100, 230, 56, "Exception", "k", "can be handled").box(410, 100, 230, 56, "Error", "o", "serious, cannot be repaired")
f.arrow(330, 52, 220, 98).arrow(390, 52, 500, 98); FIG["two"] = f.svg()
f = Fig(720, 270, "The JVM searches downwards on the call stack for a catch")
for k, (t, s) in enumerate((("methodB", "catch? no, removed"), ("methodA", "catch? no, removed"), ("main", "catch? yes, goes on here"))):
    f.box(250, 20 + k * 84, 260, 56, t, "k" if k == 2 else "a", s)
    if k: f.arrow(380, 76 + (k - 1) * 84, 380, 102 + (k - 1) * 84)
f.box(30, 28, 150, 40, "a / b", "o").arrow(182, 48, 248, 48, "throws", 0, -8); FIG["search"] = f.svg()
