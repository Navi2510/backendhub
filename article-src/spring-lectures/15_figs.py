import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 280, "The way of a request through Spring MVC")
f.box(14, 40, 130, 66, "Tomcat", "").box(280, 40, 180, 66, "DispatcherServlet", "k").box(550, 40, 156, 66, "HandlerMapping", "a", "the table").box(280, 200, 180, 62, "Controller", "a", "your method").box(550, 200, 156, 62, "Service, Repository", "")
f.arrow(146, 60, 278, 60, "1 request", 0, -8).arrow(462, 58, 548, 58, "2 who?", 0, -8).arrow(548, 90, 462, 90, "3", 0, 20).arrow(340, 108, 340, 198, "4 call", -28, 4).arrow(400, 198, 400, 108, "5 result", 34, 4).arrow(278, 90, 146, 90, "6 response", 0, 20).arrow(462, 222, 548, 222).arrow(548, 244, 462, 244); FIG["flow"] = f.svg()
f = Fig(720, 150, "Model, View, Controller")
f.box(14, 44, 180, 62, "Controller", "k", "takes the request").arrow(196, 75, 268, 75).box(270, 44, 180, 62, "Model", "a", "the data").arrow(452, 75, 524, 75).box(526, 44, 180, 62, "View", "a", "the page (HTML, JSP)"); FIG["mvc"] = f.svg()
