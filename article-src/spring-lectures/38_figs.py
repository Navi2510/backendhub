import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "A JWT has three parts")
f.box(14, 60, 200, 80, "header", "a", "which method: HS256").box(260, 60, 200, 80, "payload", "k", "who, which roles, until when").box(506, 60, 200, 80, "signature", "o", "made with the secret").text(237, 108, ".").text(483, 108, ".").text(237, 176, "anyone can read these two", "x").text(606, 176, "only the server can make this", "x"); FIG["parts"] = f.svg()
f = Fig(720, 250, "First the login, then every request with the token")
f.box(14, 40, 120, 180, "Client", "").box(586, 40, 120, 180, "Server", "k")
f.arrow(136, 66, 584, 66, "POST /auth/login, name and password", 0, -10).arrow(584, 112, 136, 112, "token", 0, -10).arrow(136, 158, 584, 158, "GET /hello, Authorization: Bearer token", 0, -10).arrow(584, 204, 136, 204, "answer", 0, -10); FIG["flow"] = f.svg()
