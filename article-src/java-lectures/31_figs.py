import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "Collection is the parent of List, Set and Queue")
f.box(280, 10, 160, 46, "Iterable").box(280, 95, 160, 50, "Collection", "k").box(70, 190, 150, 48, "List", "a").box(285, 190, 150, 48, "Set", "a").box(500, 190, 150, 48, "Queue", "a")
f.arrow(360, 95, 360, 58).arrow(145, 190, 310, 147).arrow(360, 190, 360, 147).arrow(575, 190, 410, 147); FIG["tree"] = f.svg()
f = Fig(720, 220, "removeAll takes the common elements out, retainAll keeps only them")
f.text(60, 48, "c", "x").text(110, 48, "[1, 2, 3]").text(360, 48, "given: [1, 2]", "x")
f.box(40, 80, 290, 110, "removeAll", "a", "the common ones go: [3]").box(390, 80, 290, 110, "retainAll", "k", "only the common ones stay: [1, 2]"); FIG["bulk"] = f.svg()
