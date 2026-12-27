import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "Tomcat stands between HTTP and Java")
f.box(14, 65, 130, 62, "Client", "", "speaks HTTP").arrow(146, 82, 228, 82, "text", 0, -8).arrow(228, 112, 146, 112, "text", 0, 20).box(230, 50, 200, 92, "Tomcat", "k", "servlet container").arrow(432, 82, 528, 82, "request, response", 0, -10).arrow(528, 112, 432, 112).box(530, 65, 176, 62, "UserServlet", "a", "speaks Java"); FIG["bridge"] = f.svg()
f = Fig(720, 230, "One Tomcat, several applications, several servlets")
f.box(14, 20, 180, 190, "", "").text(104, 44, "Tomcat, port 8080", "x").box(34, 62, 140, 52, "crud-app", "a").box(34, 136, 140, 52, "order-app", "a")
for k, (t, s) in enumerate((("UserServlet", "/crud-app/users"), ("StudentServlet", "/crud-app/students"), ("OrderServlet", "/order-app/orders"))):
    f.box(430, 14 + k * 70, 276, 56, t, "a" if k else "k", s).arrow(176, 88 if k < 2 else 162, 428, 42 + k * 70)
FIG["apps"] = f.svg()
