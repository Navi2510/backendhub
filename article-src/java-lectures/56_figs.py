import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "A thread pool: a queue and some workers")
f.box(10, 80, 100, 50, "Tasks", "a").arrow(112, 105, 158, 105)
f.box(160, 66, 250, 78, "").text(285, 164, "queue", "x")
for k, t in enumerate(("3", "4", "5")): f.box(172 + k * 78, 82, 68, 46, "task " + t, "")
f.arrow(412, 105, 458, 105).box(460, 20, 240, 170, "").text(580, 44, "worker threads", "x").box(480, 60, 200, 48, "T1", "k", "works on task 1").box(480, 122, 200, 48, "T2", "k", "works on task 2")
f.text(580, 212, "finished? take the next one", "x"); FIG["pool"] = f.svg()
f = Fig(720, 330, "What happens to a new task?")
Q = ("Fewer threads than corePoolSize?", "Is there room in the queue?", "Fewer threads than maximumPoolSize?")
A = ("new thread, runs this task", "wait in the queue", "extra thread, runs this task")
for k in range(3):
    y = 14 + k * 84
    f.box(40, y, 300, 46, Q[k], "a").box(440, y, 260, 46, A[k], "k").arrow(342, y + 23, 438, y + 23, "yes", 0, -8).arrow(190, y + 46, 190, y + 82, "no", 14, 0)
f.box(40, 266, 300, 46, "rejected", "o"); FIG["rules"] = f.svg()
