import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "The retry loop")
for k, (t, s) in enumerate((("read", "current = 7"), ("calculate", "next = 8"), ("compareAndSet", "is it still 7?"), ("done", "true"))):
    f.box(10 + k * 180, 30, 160, 60, t, "k" if k == 3 else "a", s)
    if k: f.arrow(172 + (k - 1) * 180, 60, 188 + (k - 1) * 180, 60)
f.box(200, 146, 240, 44, "false: somebody was quicker", "o").arrow(450, 90, 400, 144).arrow(200, 168, 90, 92, "again", -24, 6); FIG["loop"] = f.svg()
f = Fig(720, 230, "ABA: the value is the same again, but a lot has happened")
for k, (t, s) in enumerate((("A", "version 1"), ("B", "version 2"), ("A", "version 3"))):
    f.box(130 + k * 190, 50, 110, 60, t, "a" if k == 1 else "k", s)
    if k: f.arrow(242 + (k - 1) * 190, 80, 318 + (k - 1) * 190, 80, "T2", 0, -8)
f.text(185, 28, "T1 reads", "x").text(565, 28, "T1 comes back", "x")
f.text(360, 160, "without a version: A = A, all right", "x").text(360, 190, "with a version: 1 is not 3, so try again", "x"); FIG["aba"] = f.svg()
