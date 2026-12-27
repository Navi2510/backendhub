import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "A circular dependency")
f.box(60, 55, 200, 60, "OrderService", "a").box(460, 55, 200, 60, "PaymentService", "k").arrow(262, 72, 458, 72, "needs", 0, -10).arrow(458, 100, 262, 100, "needs", 0, 22).text(360, 155, "who is to be first?", "x"); FIG["circle"] = f.svg()
f = Fig(720, 290, "Singleton and prototype")
f.text(180, 22, "singleton", "x").box(120, 120, 130, 56, "one object", "k")
for x, y, t, ax, ay in ((20, 40, "getBean", 150, 118), (230, 40, "getBean", 215, 118), (20, 212, "class A", 150, 178), (230, 212, "class B", 215, 178)):
    f.box(x, y, 110, 42, t, "a").arrow(x + 55, y + (44 if y < 100 else -2), ax, ay)
f.text(540, 22, "prototype", "x")
for k, t in enumerate(("getBean", "getBean", "class A", "class B")): f.box(420, 40 + k * 60, 110, 42, t, "a").arrow(532, 61 + k * 60, 578, 61 + k * 60).box(580, 40 + k * 60, 120, 42, f"object {k+1}", "k")
FIG["scope"] = f.svg()
f = Fig(720, 200, "The proxy stands in for the real bean")
f.box(20, 70, 170, 60, "OrderService", "a").arrow(192, 100, 268, 100).box(270, 70, 170, 60, "proxy", "o", "looks like it").arrow(442, 100, 528, 100, "first call", 0, -10).box(530, 70, 170, 60, "PaymentService", "k", "the real one").text(360, 180, "at the start only the first two exist", "x"); FIG["proxy"] = f.svg()
