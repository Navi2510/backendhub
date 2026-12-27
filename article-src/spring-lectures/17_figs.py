import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Two ways back to the client")
f.box(14, 30, 110, 60, "Client", "").arrow(126, 60, 198, 60).box(200, 30, 140, 60, "Controller", "a").arrow(342, 60, 414, 60).box(416, 30, 130, 60, "Service", "a").arrow(548, 60, 600, 60).box(602, 30, 108, 60, "Repository", "")
f.arrow(480, 92, 420, 158, "exception", 40, 6).box(230, 160, 260, 56, "GlobalExceptionHandler", "k").arrow(228, 185, 75, 92, "404, 409, 500", -46, 26); FIG["ways"] = f.svg()
