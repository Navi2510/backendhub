import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 270, "Four roles")
f.box(14, 100, 130, 60, "You", "", "resource owner").box(290, 100, 150, 60, "Our app", "k", "client").box(560, 20, 146, 64, "Google login", "a", "authorization server").box(560, 180, 146, 64, "Google Calendar", "a", "resource server")
f.arrow(146, 130, 288, 130, "wants to use it", 0, -10).arrow(442, 116, 558, 56).arrow(558, 74, 442, 134, "access token", 54, 14).arrow(442, 150, 558, 208, "with the token", -26, 26); FIG["roles"] = f.svg()
f = Fig(720, 340, "Authorization code flow")
f.box(14, 20, 130, 300, "Our server", "k").box(296, 20, 130, 200, "Browser", "").box(576, 20, 130, 300, "Google", "a")
f.arrow(294, 56, 146, 56, "1 login", 0, -9).arrow(146, 100, 294, 100, "2 go to Google", 0, -9).arrow(428, 130, 574, 130, "3 log in, consent", 0, -9).arrow(574, 170, 428, 170, "4 code", 0, -9).arrow(294, 190, 146, 190, "4 code", 0, -9)
f.arrow(146, 262, 574, 262, "5 code (directly, without the browser)", 0, -9).arrow(574, 304, 146, 304, "6 tokens", 0, -9); FIG["flow"] = f.svg()
