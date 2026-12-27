import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "Before and after dependency injection")
f.text(170, 24, "before", "x").box(80, 40, 180, 50, "OrderService", "a").arrow(170, 92, 170, 158, "creates", 36, 4).box(80, 160, 180, 50, "EmailService", "k").text(170, 236, "control is inside", "x")
f.text(530, 24, "after", "x").box(440, 40, 180, 50, "Main", "k").arrow(490, 92, 440, 158, "creates", -40, 0).arrow(570, 92, 620, 158, "creates", 40, 0).box(350, 160, 160, 50, "EmailService", "a").box(550, 160, 160, 50, "OrderService", "a").arrow(512, 185, 548, 185).text(530, 236, "Main hands it in, control is outside", "x"); FIG["ioc"] = f.svg()
f = Fig(720, 210, "OrderService knows only the interface")
f.box(20, 70, 170, 56, "OrderService", "k").arrow(192, 98, 268, 98).box(270, 70, 200, 56, "NotificationService", "a", "interface")
for k, t in enumerate(("EmailService", "SmsService", "PopNotificationService")): f.box(515, 12 + k * 64, 200, 46, t, "").arrow(513, 35 + k * 64, 472, 86 + k * 12)
FIG["iface"] = f.svg()
f = Fig(720, 200, "The Spring IoC container")
f.box(20, 20, 680, 160, "").text(360, 46, "Spring IoC container", "x").box(60, 80, 170, 56, "EmailService", "a", "bean").box(450, 80, 210, 56, "OrderService", "a", "bean").arrow(232, 108, 448, 108, "connects them", 0, -10).text(360, 162, "creates, manages, connects", "x"); FIG["cont"] = f.svg()
