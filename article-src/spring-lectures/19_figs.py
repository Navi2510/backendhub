import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "Filters stand before the DispatcherServlet")
f.box(10, 70, 90, 62, "Client", "").box(150, 70, 90, 62, "Filter 1", "k").box(290, 70, 90, 62, "Filter 2", "k").box(430, 70, 140, 62, "Dispatcher", "").box(620, 70, 92, 62, "Controller", "a")
for a, b in ((102, 148), (242, 288), (382, 428), (572, 618)):
    f.arrow(a, 88, b, 88).arrow(b, 116, a, 116)
f.text(265, 40, "request: 1, 2", "x").text(265, 168, "response: 2, 1", "x"); FIG["chain"] = f.svg()
