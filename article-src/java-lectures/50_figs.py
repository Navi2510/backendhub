import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 300, "Two times count++, but only one is counted")
f.text(130, 24, "T1", "x").text(360, 24, "count", "x").text(590, 24, "T2", "x")
L = [("read: 0", "", "0"), ("", "read: 0", "0"), ("add: 1", "", "0"), ("", "add: 1", "0"), ("write 1", "", "1"), ("", "write 1", "1")]
for k, (a, b, c) in enumerate(L):
    y = 36 + k * 42
    if a: f.box(50, y, 160, 34, a, "a")
    if b: f.box(510, y, 160, 34, b, "a")
    f.box(325, y, 70, 34, c, "k" if k > 3 else "")
FIG["lost"] = f.svg()
f = Fig(720, 270, "Each core works with its own cache")
for k, (t, v) in enumerate((("T1 on core 1", "flag = true"), ("T2 on core 2", "flag = false"))):
    x = 60 + k * 340
    f.box(x, 14, 260, 46, t, "a").box(x, 90, 260, 46, "cache: " + v, "k" if k == 0 else "o").arrow(x + 130, 60, x + 130, 88)
f.box(200, 196, 320, 50, "memory: flag = true", "k").arrow(190, 136, 300, 194, "written", -46, 6)
f.text(560, 170, "T2 does not look here again", "x"); FIG["cache"] = f.svg()
