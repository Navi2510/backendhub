import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 300, "Features stand upright, cross-cutting concerns lie across")
for k, t in enumerate(("StudentService", "OrderService", "PaymentService")):
    f.box(190 + k * 176, 14, 156, 270, "", "").text(268 + k * 176, 40, t, "x")
for k, t in enumerate(("Logging", "Security", "Time")):
    f.box(20, 66 + k * 72, 686, 50, "", "a").text(90, 97 + k * 72, t, "x")
FIG["cross"] = f.svg()
f = Fig(720, 170, "One wrapper around the other")
f.box(14, 50, 120, 62, "Controller", "").arrow(136, 81, 178, 81).box(180, 50, 150, 62, "TimeDecorator", "a").arrow(332, 81, 374, 81).box(376, 50, 160, 62, "LoggingDecorator", "a").arrow(538, 81, 574, 81).box(576, 50, 134, 62, "ServiceImpl", "k"); FIG["deco"] = f.svg()
