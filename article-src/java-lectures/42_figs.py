import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 330, "Fork: split the work. Join: put the results together")
f.box(230, 10, 260, 42, "1 2 3 4 5 6 7 8 9 10", "a")
f.box(90, 86, 200, 42, "1 2 3 4 5", "a").box(430, 86, 200, 42, "6 7 8 9 10", "a")
f.arrow(320, 52, 210, 84).arrow(400, 52, 510, 84)
for k, t in enumerate(("1 2", "3 4 5", "6 7", "8 9 10")):
    f.box(20 + k * 175, 166, 150, 50, t, "", "thread %d" % (k + 1))
    f.arrow((190 if k < 2 else 530) + (-40 if k % 2 == 0 else 40), 128, 95 + k * 175, 164)
    f.arrow(95 + k * 175, 216, 300 + k * 40, 266)
f.box(230, 268, 260, 46, "2 4 6 8 10 12 14 16 18 20", "k")
f.text(690, 100, "fork", "x").text(690, 262, "join", "x"); FIG["fork"] = f.svg()
f = Fig(720, 210, "A race condition: two threads write into the same slot")
for k, t in enumerate(("2", "4", "?", "")): f.box(230 + k * 65, 84, 60, 50, t, "o" if k == 2 else "a")
f.box(60, 14, 150, 40, "thread 1: add 6", "").box(510, 14, 150, 40, "thread 2: add 8", "")
f.arrow(210, 44, 372, 82).arrow(510, 44, 408, 82).text(360, 175, "both see: slot 2 is free. One value is lost", "x"); FIG["race"] = f.svg()
