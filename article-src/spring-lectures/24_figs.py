import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "How to read an execution expression")
x = 14
for t, s, c, w in (("execution", "designator", "k", 110), ("*", "returns", "a", 80), ("in.app.service", "package", "a", 150), (".StudentService", "class", "a", 150), (".get*", "method", "a", 80), ("(..)", "parameters", "a", 100)):
    f.box(x, 60, w, 66, t, c, s); x += w + 5
FIG["read"] = f.svg()
f = Fig(720, 260, "Two kinds of proxy")
f.text(180, 26, "JDK dynamic proxy", "x").box(90, 40, 180, 54, "CommonService", "", "interface").box(14, 170, 150, 60, "Proxy", "k").box(196, 170, 150, 60, "StudentService", "a").arrow(89, 168, 150, 96).arrow(271, 168, 210, 96)
f.text(550, 26, "CGLIB proxy", "x").box(460, 40, 180, 54, "StudentService", "a", "class").box(460, 170, 180, 60, "Proxy", "k", "a subclass").arrow(550, 168, 550, 96); FIG["kinds"] = f.svg()
