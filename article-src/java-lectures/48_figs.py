import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "What start() does")
for k, (t, s) in enumerate((("t1.start()", "in main"), ("JVM asks the OS", "a new thread, please"), ("Stack + PC", "its own"), ("run()", "in the new thread"))):
    f.box(10 + k * 180, 40, 160, 64, t, "k" if k == 3 else "a", s)
    if k: f.arrow(172 + (k - 1) * 180, 72, 188 + (k - 1) * 180, 72)
f.text(360, 150, "main does not wait, it goes on at once", "x"); FIG["start"] = f.svg()
f = Fig(720, 330, "The six states of a thread")
f.box(20, 130, 110, 50, "NEW", "a").box(230, 130, 150, 50, "RUNNABLE", "k", "ready or running").box(560, 130, 145, 50, "TERMINATED", "a")
f.box(225, 14, 160, 46, "BLOCKED", "o").box(60, 262, 160, 46, "WAITING", "o").box(390, 262, 190, 46, "TIMED_WAITING", "o")
f.arrow(130, 155, 228, 155, "start()", 0, -8).arrow(380, 155, 558, 155, "run() is over", 0, -8)
f.arrow(280, 130, 280, 62).arrow(330, 60, 330, 128).arrow(250, 180, 160, 260).arrow(200, 262, 285, 182).arrow(345, 180, 440, 260).arrow(480, 262, 372, 182)
f.text(150, 90, "no lock free", "x").text(430, 90, "got the lock", "x").text(100, 226, "wait(), join()", "x").text(560, 226, "sleep(ms), join(ms)", "x")
FIG["states"] = f.svg()
