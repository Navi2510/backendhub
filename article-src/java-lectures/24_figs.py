import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "Code that knows only Payment works with every kind of payment")
f.box(20, 70, 150, 60, "your code", "").box(280, 70, 160, 60, "Payment", "k", "pay()").arrow(170, 100, 278, 100)
for k, t in enumerate(("CreditCard", "DebitCard", "UPI, tomorrow")): f.box(540, 12 + k * 66, 160, 52, t, "o" if k == 2 else "a").arrow(540, 38 + k * 66, 442, 88 + k * 12)
FIG["pay"] = f.svg()
f = Fig(720, 240, "The diamond: with abstract methods there is no body to choose from")
f.box(290, 10, 140, 50, "A", "", "fun();").box(110, 95, 140, 50, "B", "a", "fun();").box(470, 95, 140, 50, "C", "a", "fun();").box(270, 180, 180, 52, "class D", "k", "writes fun() once")
f.arrow(200, 95, 310, 62).arrow(520, 95, 410, 62).arrow(310, 180, 200, 147).arrow(410, 180, 520, 147); FIG["dia"] = f.svg()
