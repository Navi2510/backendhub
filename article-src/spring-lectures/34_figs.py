import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "REQUIRED joins, REQUIRES_NEW stands alone")
f.text(180, 24, "REQUIRED", "x").text(540, 24, "REQUIRES_NEW", "x")
f.box(20, 40, 320, 170, "", "k").box(50, 64, 260, 50, "placeOrder", "a").box(50, 138, 260, 50, "audit", "a")
f.box(380, 40, 320, 78, "", "k").box(410, 54, 260, 50, "placeOrder", "a").box(380, 132, 320, 78, "", "k").box(410, 146, 260, 50, "audit", "a"); FIG["prop"] = f.svg()
f = Fig(720, 130, "The more isolation, the less can run side by side")
for k, t in enumerate(("UNCOMMITTED", "COMMITTED", "REPEATABLE READ", "SERIALIZABLE")):
    f.box(14 + k * 178, 40, 160, 56, t, "k" if k == 3 else "a", ("READ_UNCOMMITTED", "READ_COMMITTED", "", "")[k])
    if k: f.arrow(14 + (k - 1) * 178 + 162, 68, 12 + k * 178, 68)
FIG["iso"] = f.svg()
