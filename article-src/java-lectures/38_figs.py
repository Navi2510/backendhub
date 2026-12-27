import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 280, "The four core interfaces")
for k, (n, i, o, m) in enumerate((("Function", "T", "R", "apply"), ("Consumer", "T", "", "accept"), ("Supplier", "", "T", "get"), ("Predicate", "T", "boolean", "test"))):
    y = 12 + k * 66
    f.box(270, y, 180, 50, n, "k", m)
    if i: f.box(90, y + 4, 90, 42, i, "a").arrow(182, y + 25, 268, y + 25)
    if o: f.box(540, y + 4, 110, 42, o, "a").arrow(452, y + 25, 538, y + 25)
    if not i: f.text(135, y + 30, "nothing")
    if not o: f.text(595, y + 30, "nothing")
FIG["four"] = f.svg()
f = Fig(720, 170, "f.andThen(g): the output of f is the input of g")
f.box(20, 55, 70, 50, "2", "").box(190, 45, 130, 70, "f", "k", "x + 2").box(420, 45, 130, 70, "g", "k", "x * 3").box(640, 55, 60, 50, "12", "").arrow(92, 80, 188, 80, "T", 0, -8).arrow(322, 80, 418, 80, "4: type R", 0, -8).arrow(552, 80, 638, 80, "V", 0, -8).text(360, 148, "together: Function from T to V", "x"); FIG["then"] = f.svg()
