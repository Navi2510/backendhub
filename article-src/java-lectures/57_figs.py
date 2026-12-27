import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "A chain: each step starts when the one before is done")
for k, (t, s) in enumerate((("supplyAsync", "gives 10"), ("thenApply", "makes 20"), ("thenAccept", "prints it"), ("thenRun", "done"))):
    f.box(10 + k * 180, 40, 160, 60, t, "k" if k == 0 else "a", s)
    if k: f.arrow(172 + (k - 1) * 180, 70, 188 + (k - 1) * 180, 70)
f.text(360, 145, "main is not stopped anywhere", "x"); FIG["chain"] = f.svg()
f = Fig(720, 290, "Work stealing")
for k, (t, s) in enumerate((("T1", "busy"), ("T2", "nothing to do"))):
    x = 60 + k * 340
    f.box(x, 16, 260, 50, t, "k" if k == 0 else "a", s).box(x, 96, 260, 150, "").text(x + 130, 268, "own queue of " + t, "x")
f.box(80, 112, 220, 40, "part 2", "a").box(80, 160, 220, 40, "part 3", "a").box(420, 150, 220, 40, "empty", "o")
f.arrow(302, 180, 498, 68).text(360, 84, "steals", "x"); FIG["steal"] = f.svg()
f = Fig(720, 280, "Many virtual threads on few real ones")
for k in range(8): f.box(20 + k * 86, 20, 78, 40, "V%d" % (k + 1), "o" if k in (2, 5, 6) else "a")
for k in range(3): f.box(120 + k * 180, 130, 130, 46, "carrier %d" % (k + 1), "k")
f.arrow(59, 60, 160, 128).arrow(145, 60, 360, 128).arrow(317, 60, 540, 128)
f.text(575, 90, "dashed: waiting for a database", "x").box(120, 216, 490, 44, "operating system: 3 threads", "").arrow(185, 176, 185, 214).arrow(365, 176, 365, 214).arrow(545, 176, 545, 214); FIG["virt"] = f.svg()
