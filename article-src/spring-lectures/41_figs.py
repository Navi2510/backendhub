import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
def big(f):
    f.box(14, 20, 100, 50, "Admin", "").box(200, 20, 170, 50, "API Management", "k").box(560, 20, 146, 50, "MySQL", "a").arrow(116, 45, 198, 45).arrow(372, 45, 558, 45)
    f.box(14, 130, 100, 50, "Client", "").box(200, 130, 170, 50, "Smart Gateway", "k").box(560, 130, 146, 50, "Target server", "a").arrow(116, 155, 198, 155).arrow(372, 155, 558, 155)
    f.arrow(250, 128, 250, 72, "fetch routes", -48, 4)
    f.box(14, 240, 130, 50, "Redis", "a").arrow(236, 182, 130, 238).box(260, 240, 130, 50, "Kafka", "a").arrow(310, 182, 320, 238, "events", 34, 4).box(430, 240, 110, 50, "Analytics", "k").box(590, 240, 116, 50, "MongoDB", "a").arrow(392, 265, 428, 265).arrow(542, 265, 588, 265)
    f.arrow(366, 72, 382, 238, "changed!", 38, -30)
    return f
f = Fig(720, 230, "Without and with a gateway")
f.box(14, 90, 80, 50, "Client", "")
for k, t in enumerate(("Orders", "Users", "Payment")): f.box(200, 20 + k * 70, 110, 50, t, "a").arrow(96, 115, 198, 45 + k * 70)
f.box(370, 90, 80, 50, "Client", "").arrow(452, 115, 486, 115).box(488, 60, 90, 110, "Gateway", "k")
for k, t in enumerate(("Orders", "Users", "Payment")): f.box(620, 20 + k * 70, 90, 50, t, "a").arrow(580, 115, 618, 45 + k * 70)
FIG["why"] = f.svg()
FIG["all"] = big(Fig(720, 310, "GateKeeper as a whole")).svg()
