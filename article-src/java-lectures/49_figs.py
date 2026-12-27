import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "t1.join() stops the caller, not t1")
f.text(50, 55, "main", "x").box(100, 32, 130, 40, "runs", "a").box(240, 32, 270, 40, "WAITING", "o", "").box(520, 32, 170, 40, "goes on", "a")
f.text(50, 135, "t1", "x").box(170, 112, 340, 40, "runs", "k").arrow(165, 72, 175, 110).arrow(505, 112, 535, 74)
f.text(300, 186, "main calls t1.join() and waits until t1 is finished", "x"); FIG["join"] = f.svg()
