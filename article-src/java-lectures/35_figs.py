import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "The free places at the start are used again")
for k, v in enumerate(("9", "10", "6", "7")): f.box(200 + k * 84, 60, 76, 54, v, "k" if k < 2 else "a").text(238 + k * 84, 50, str(k))
f.arrow(406, 175, 406, 116).text(406, 196, "front", "x").arrow(322, 175, 322, 116).text(322, 196, "rear", "x").text(610, 92, "after 3 comes 0", "x"); FIG["circ"] = f.svg()
f = Fig(720, 330, "The Queue family")
f.box(270, 8, 180, 40, "Collection").box(60, 84, 150, 44, "List", "", "interface").box(285, 84, 150, 44, "Queue", "k", "interface").box(285, 164, 150, 44, "Deque", "k", "interface").box(530, 164, 170, 44, "PriorityQueue", "a").box(60, 260, 150, 44, "LinkedList", "a").box(285, 260, 150, 44, "ArrayDeque", "a")
f.arrow(135, 84, 300, 50).arrow(360, 84, 360, 50).arrow(360, 164, 360, 130).arrow(590, 164, 437, 118).arrow(135, 260, 135, 130).arrow(200, 260, 300, 210).arrow(360, 260, 360, 210); FIG["fam"] = f.svg()
f = Fig(720, 190, "A deque has two open ends, and a stack uses only one of them")
f.text(130, 24, "front (first)", "x").text(590, 24, "rear (last)", "x")
for k, v in enumerate((7, 5, 4)): f.box(240 + k * 84, 60, 76, 60, str(v), "a")
f.arrow(120, 72, 236, 72, "offerFirst", 0, -8).arrow(236, 108, 120, 108, "pollFirst", 0, 20).arrow(600, 72, 494, 72, "offerLast", 0, -8).arrow(494, 108, 600, 108, "pollLast", 0, 20).text(180, 165, "stack: push and pop here", "x"); FIG["deque"] = f.svg()
f = Fig(720, 270, "A min heap as a tree and as an array")
P = [(10, 160, 10), (30, 80, 90), (20, 240, 90), (40, 30, 175), (50, 130, 175)]
for a, b in ((0, 1), (0, 2), (1, 3), (1, 4)): f.arrow(P[a][1] + 35, P[a][2] + 44, P[b][1] + 35, P[b][2] - 2)
for k, (v, x, y) in enumerate(P): f.box(x, y, 70, 44, str(v), "k" if k == 0 else "a").text(x + 80, y + 14, str(k))
for k, (v, x, y) in enumerate(P): f.box(380 + k * 62, 90, 56, 48, str(v), "k" if k == 0 else "a").text(408 + k * 62, 80, str(k))
f.text(535, 185, "left child: 2i + 1", "x").text(535, 208, "right child: 2i + 2", "x").text(535, 231, "parent: (i - 1) / 2", "x"); FIG["heap"] = f.svg()
