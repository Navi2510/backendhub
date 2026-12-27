import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "The proxy stands before the target")
f.box(14, 60, 140, 66, "Controller", "").arrow(156, 82, 238, 82, "call", 0, -8).arrow(238, 108, 156, 108).box(240, 50, 200, 86, "Proxy", "k", "runs the advice").arrow(442, 82, 524, 82, "call", 0, -8).arrow(524, 108, 442, 108).box(526, 60, 180, 66, "StudentService", "a", "the target"); FIG["proxy"] = f.svg()
