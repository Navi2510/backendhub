import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 300, "The List family")
f.box(270, 8, 180, 40, "Collection").box(240, 78, 240, 44, "SequencedCollection", "o", "since Java 21").box(290, 152, 140, 44, "List", "k").arrow(360, 78, 360, 50).arrow(360, 152, 360, 124)
f.box(40, 240, 150, 46, "ArrayList", "a").box(220, 240, 150, 46, "LinkedList", "a").box(400, 240, 130, 46, "Vector").box(570, 240, 120, 46, "Stack").arrow(115, 240, 315, 198).arrow(295, 240, 345, 198).arrow(465, 240, 395, 198).arrow(570, 263, 532, 263); FIG["fam"] = f.svg()
f = Fig(720, 230, "set replaces, add makes room")
for k, v in enumerate((2, 3, 4, 5)): f.box(230 + k * 64, 14, 58, 42, str(v), "a").text(259 + k * 64, 72, str(k))
f.text(60, 114, "set(1, 6)", "x").text(60, 184, "add(1, 6)", "x")
for k, v in enumerate((2, 6, 4, 5)): f.box(230 + k * 64, 90, 58, 42, str(v), "k" if k == 1 else "a")
for k, v in enumerate((2, 6, 3, 4, 5)): f.box(230 + k * 64, 160, 58, 42, str(v), "k" if k == 1 else "a")
f.text(620, 188, "3, 4, 5 moved", "x"); FIG["setadd"] = f.svg()
f = Fig(720, 190, "Capacity is the number of places, size the number of elements")
for k in range(9): f.box(60 + k * 66, 50, 60, 46, str((1, 2, 3, 4, 5, 6, 7)[k]) if k < 7 else "", "a" if k < 7 else "o")
f.arrow(290, 130, 62, 130).arrow(290, 130, 520, 130).text(290, 152, "size = 7", "x").text(360, 30, "capacity = 9", "x"); FIG["cap"] = f.svg()
f = Fig(720, 200, "In a doubly linked list each node knows both neighbours")
for k, v in enumerate((1, 2, 3, 4)):
    f.box(60 + k * 165, 40, 100, 54, str(v), "a")
    if k: f.arrow(162 + (k - 1) * 165, 58, 223 + (k - 1) * 165, 58).arrow(223 + (k - 1) * 165, 78, 162 + (k - 1) * 165, 78)
f.arrow(110, 150, 110, 96).arrow(605, 150, 605, 96).text(110, 172, "first", "x").text(605, 172, "last", "x"); FIG["dll"] = f.svg()
