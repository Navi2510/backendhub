import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Before and after the check")
f.box(20, 30, 270, 180, "", "a").text(155, 56, "before", "x").text(155, 90, "principal: aditya").text(155, 118, "credentials: secret123").text(155, 146, "authorities: none").text(155, 174, "authenticated: false")
f.arrow(292, 120, 428, 120, "check", 0, -12)
f.box(430, 30, 270, 180, "", "k").text(565, 56, "after", "x").text(565, 90, "principal: UserDetails").text(565, 118, "credentials: null").text(565, 146, "authorities: ROLE_USER").text(565, 174, "authenticated: true"); FIG["auth"] = f.svg()
f = Fig(720, 240, "Where the server gets the user from")
f.text(180, 24, "stateful", "x").text(540, 24, "stateless", "x")
f.box(20, 44, 130, 56, "Browser", "").box(210, 44, 130, 56, "Server", "k").box(210, 160, 130, 56, "Sessions", "a").arrow(152, 72, 208, 72).arrow(275, 102, 275, 158, "look up", 34, 4).text(84, 126, "cookie: ABC123")
f.box(390, 44, 130, 56, "Client", "").box(570, 44, 130, 56, "Server", "k").box(570, 160, 130, 56, "check token", "a").arrow(522, 72, 568, 72).arrow(635, 102, 635, 158).text(452, 126, "Bearer token"); FIG["state"] = f.svg()
f = Fig(720, 130, "Security stands before the DispatcherServlet")
for k, (t, c) in enumerate((("Client", ""), ("Tomcat", ""), ("Security filters", "k"), ("DispatcherServlet", "a"), ("Controller", "a"))):
    f.box(8 + k * 143, 40, 126, 56, t, c)
    if k: f.arrow(8 + (k - 1) * 143 + 127, 68, 7 + k * 143, 68)
FIG["filters"] = f.svg()
