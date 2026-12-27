import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 270, "Four roles")
f.box(14, 100, 130, 60, "You", "", "resource owner").box(290, 100, 150, 60, "Our app", "k", "client").box(560, 20, 146, 64, "Google login", "a", "authorization server").box(560, 180, 146, 64, "Google Calendar", "a", "resource server")
f.arrow(146, 130, 288, 130, "wants to use it", 0, -10).arrow(442, 116, 558, 56).arrow(558, 74, 442, 134, "access token", 54, 14).arrow(442, 150, 558, 208, "with the token", -26, 26); FIG["roles"] = f.svg()
f = Fig(720, 330, "Authorization code flow")
f.box(14, 20, 130, 290, "Browser", "").box(296, 20, 130, 290, "Our server", "k").box(576, 20, 130, 290, "Google", "a")
f.arrow(146, 60, 294, 60, "1 login", 0, -9).arrow(294, 100, 146, 100, "2 go to Google", 0, -9).arrow(146, 150, 294, 150).arrow(428, 150, 574, 150, "3 log in, consent", 0, -9).arrow(574, 196, 428, 196).arrow(294, 196, 146, 196, "4 back with code", 0, -9).arrow(428, 244, 574, 244, "5 code", 0, -9).arrow(574, 288, 428, 288, "6 tokens", 0, -9); FIG["flow"] = f.svg()
