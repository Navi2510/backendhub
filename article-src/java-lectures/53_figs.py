import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "Many readers together, a writer alone")
f.box(20, 20, 330, 180, "").text(185, 44, "read lock: shared", "x")
for k in range(3): f.box(40 + k * 100, 84, 90, 50, "R%d" % (k + 1), "a", "reads")
f.box(370, 20, 330, 180, "").text(535, 44, "write lock: exclusive", "x").box(480, 84, 110, 50, "W1", "k", "writes")
f.text(185, 172, "a writer must wait outside", "x").text(535, 172, "all the others wait outside", "x"); FIG["rw"] = f.svg()
f = Fig(720, 190, "An optimistic read takes no lock")
for k, (t, s) in enumerate((("stamp", "tryOptimisticRead"), ("read", "copy the value"), ("validate", "has anybody written?"), ("use it", "no: finished"))):
    f.box(10 + k * 180, 24, 160, 60, t, "k" if k == 3 else "a", s)
    if k: f.arrow(172 + (k - 1) * 180, 54, 188 + (k - 1) * 180, 54)
f.box(330, 126, 240, 44, "yes: read again with a real lock", "o").arrow(450, 84, 450, 124); FIG["opt"] = f.svg()
f = Fig(720, 220, "Semaphore with 2 permits")
f.box(270, 24, 260, 130, "").text(400, 48, "2 at the same time", "x").box(290, 70, 100, 50, "T1", "k").box(410, 70, 100, 50, "T2", "k")
f.box(20, 40, 90, 44, "T3", "o").box(20, 100, 90, 44, "T4", "o").arrow(112, 62, 268, 82).arrow(112, 122, 268, 102)
f.text(190, 190, "no permit left: wait", "x").text(620, 95, "release()", "x").arrow(530, 95, 580, 95); FIG["sema"] = f.svg()
