import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "Producer and consumer share a box")
f.box(20, 50, 150, 60, "Producer", "a", "T1").box(285, 40, 150, 80, "Box", "k", "room for one").box(550, 50, 150, 60, "Consumer", "a", "T2")
f.arrow(172, 80, 283, 80, "puts in", 0, -8).arrow(437, 80, 548, 80, "takes out", 0, -8)
f.text(95, 145, "full? then wait", "x").text(625, 145, "empty? then wait", "x"); FIG["box"] = f.svg()
f = Fig(720, 260, "wait() and notify()")
f.box(20, 100, 150, 56, "has the lock", "k", "in synchronized").box(285, 20, 150, 56, "WAITING", "o", "waiting queue").box(550, 100, 150, 56, "BLOCKED", "a", "wants the lock").box(285, 180, 150, 56, "lock is free", "")
f.arrow(120, 100, 283, 52, "wait(): gives the lock back", -66, -14).arrow(437, 52, 600, 98, "notify() by another", 66, -14).arrow(600, 158, 437, 206).arrow(283, 206, 120, 158)
FIG["wait"] = f.svg()
f = Fig(720, 250, "Why notify() alone can end in a deadlock")
L = ("C1 and C2 wait: the box is empty", "P1 fills the box, notify() wakes C1", "P2 is faster than C1: box full, P2 waits", "C1 empties the box, notify() wakes C2", "C2: box empty, waits again. All are asleep")
for k, t in enumerate(L): f.box(130, 8 + k * 48, 460, 38, t, "o" if k == 4 else "a")
FIG["dead"] = f.svg()
