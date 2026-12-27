import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 330, "The way through the gateway")
S = ("1 find the route", "2 rate limit", "3 idempotency", "4 headers of the request", "5 send to the target", "6 headers of the answer", "7 keep the answer", "8 back to the client")
for k, t in enumerate(S):
    col, row = (0, k) if k < 4 else (1, 7 - k)
    x, y = 60 + col * 330, 20 + row * 76
    f.box(x, y, 270, 50, t, "k" if k in (0, 4) else "a")
    if k in (1, 2, 3): f.arrow(x + 135, y - 24, x + 135, y - 2)
    if k in (5, 6, 7): f.arrow(x + 135, y + 74, x + 135, y + 52)
f.arrow(332, 273, 388, 273)
FIG["eight"] = f.svg()
