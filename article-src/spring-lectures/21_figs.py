import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "Filter outside, interceptor inside")
f.box(10, 50, 90, 62, "Client", "").box(144, 50, 90, 62, "Filter", "a").box(278, 50, 130, 62, "Dispatcher", "").box(452, 50, 120, 62, "Interceptor", "k").box(616, 50, 96, 62, "Controller", "a")
for a, b in ((102, 142), (236, 276), (410, 450), (574, 614)):
    f.arrow(a, 70, b, 70).arrow(b, 94, a, 94)
f.text(189, 146, "servlet world", "x").text(512, 146, "Spring MVC", "x"); FIG["place"] = f.svg()
f = Fig(720, 400, "What the DispatcherServlet calls, one after the other")
f.box(40, 14, 200, 372, "DispatcherServlet", "k")
for k, (t, s, c) in enumerate((("HandlerMapping", "which method?", ""), ("preHandle", "may stop the request", "a"), ("HandlerAdapter", "calls the controller", ""), ("postHandle", "after the controller", "a"), ("afterCompletion", "everything finished", "a"))):
    y = 14 + k * 76
    f.arrow(242, y + 30, 398, y + 30, str(k + 1), 0, -8).box(400, y, 280, 60, t, c, s)
FIG["flow"] = f.svg()
