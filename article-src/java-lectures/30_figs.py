import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "next gives the value and moves one step on")
for k, v in enumerate((10, 20, 30, 40, 50)): f.box(70 + k * 100, 30, 92, 54, str(v), "a").text(116 + k * 100, 104, str(k))
f.box(580, 30, 92, 54, "", "o").arrow(116, 165, 116, 116).arrow(216, 165, 216, 116).arrow(626, 165, 626, 92)
f.text(116, 188, "pos = 0", "x").text(230, 188, "after one next()", "x").text(610, 188, "pos = 5: hasNext() false", "x"); FIG["cursor"] = f.svg()
f = Fig(720, 250, "The list is Iterable and hands out an Iterator")
f.box(40, 20, 230, 64, "Iterable", "k", "iterator()").box(450, 20, 230, 64, "Iterator", "k", "hasNext(), next()").box(40, 165, 230, 64, "ArrayList", "a", "keeps the data").box(450, 165, 230, 64, "ArrayListIterator", "a", "keeps the position").arrow(155, 165, 155, 86, "implements", 46, 4).arrow(565, 165, 565, 86, "implements", 46, 4).arrow(272, 197, 448, 197, "creates", 0, -8); FIG["two"] = f.svg()
f = Fig(720, 220, "Two iterators on one list have two positions")
for k, v in enumerate((10, 20, 30)): f.box(200 + k * 110, 85, 100, 54, str(v), "a")
f.box(20, 10, 150, 46, "outer: pos 1", "k").box(20, 165, 150, 46, "inner: pos 2", "k").arrow(172, 33, 340, 83).arrow(172, 188, 445, 141); FIG["nest"] = f.svg()
