import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "Two kinds of rules, one container")
f.box(20, 20, 210, 60, "AppConfig.java", "a", "annotations").box(20, 120, 210, 60, "beans.xml", "a", "XML tags").arrow(232, 50, 288, 88).arrow(232, 150, 288, 112).box(290, 70, 180, 60, "bean definitions", "k").arrow(472, 100, 528, 100).box(530, 70, 170, 60, "beans", "a", "from here all the same"); FIG["two"] = f.svg()
f = Fig(720, 190, "How a property finds its setter")
f.box(20, 20, 320, 56, "name=\"paymentService\"", "a", "which setter?").arrow(342, 48, 418, 48).box(420, 20, 280, 56, "setPaymentService(...)", "k", "in OrderService")
f.box(20, 112, 320, 56, "ref=\"paymentService\"", "a", "which bean?").arrow(342, 140, 418, 140).box(420, 112, 280, 56, "id=\"paymentService\"", "k", "another bean in the file"); FIG["prop"] = f.svg()
