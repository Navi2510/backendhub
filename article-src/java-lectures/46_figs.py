import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "How the heap is divided")
f.box(20, 40, 150, 70, "Eden", "k", "all new objects").box(175, 40, 85, 70, "S0", "a").box(265, 40, 85, 70, "S1", "a").box(370, 40, 220, 70, "Old", "", "long-lived objects").box(610, 40, 95, 70, "Pool", "", "strings")
f.text(185, 140, "young generation: minor GC, often", "x").text(480, 140, "old generation: major GC, seldom", "x"); FIG["heap"] = f.svg()
f = Fig(720, 170, "The way of an object that stays alive")
for k, (t, s) in enumerate((("Eden", "born"), ("S0", "age 1"), ("S1", "age 2"), ("S0", "age 3"), ("Old", "age 15"))):
    x = 15 + k * 146
    f.box(x, 40, 100, 60, t, "k" if k in (0, 4) else "a", s)
    if k: f.arrow(x - 44, 70, x - 2, 70, "..." if k == 4 else "GC", 0, -8)
f.text(360, 140, "whoever is not reachable at a GC is gone", "x"); FIG["way"] = f.svg()
f = Fig(720, 330, "Three ways to clean up (B and D are not reachable)")
def row(y, items, cap):
    f.text(95, y + 26, cap, "x")
    for k, t in enumerate(items): f.box(200 + k * 95, y, 80, 42, t, "o" if t in ("B", "D", "") else "a")
row(16, "ABCDE", "before"); row(94, ("A", "", "C", "", "E"), "mark and sweep"); row(172, ("A", "C", "E"), "mark and compact"); row(250, ("A", "C", "E"), "copying")
f.text(590, 198, "one free block", "x").text(590, 276, "in the next space", "x"); FIG["algo"] = f.svg()
