import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "Program, process, thread")
f.box(20, 40, 160, 70, "Program", "a", "a file on the disk").box(270, 40, 170, 70, "Process", "k", "running, in RAM").box(530, 40, 170, 70, "Threads", "a", "do the work")
f.arrow(182, 75, 268, 75, "start", 0, -8).arrow(442, 75, 528, 75, "contains", 0, -8)
f.text(360, 145, "Demo.class  →  java Demo  →  main thread, T1, T2 ...", "x"); FIG["ppt"] = f.svg()
f = Fig(720, 290, "Inside a Java process")
f.box(20, 14, 680, 262, "").text(80, 38, "process", "x").box(40, 50, 640, 212, "").text(80, 72, "JVM", "x")
f.box(60, 84, 290, 50, "Heap", "k", "shared").box(370, 84, 290, 50, "Method area", "k", "shared")
for k, t in enumerate(("main thread", "T1", "T2")):
    x = 60 + k * 205
    f.box(x, 156, 190, 90, "").text(x + 95, 176, t, "x").box(x + 12, 190, 80, 42, "Stack", "a").box(x + 100, 190, 78, 42, "PC", "a")
FIG["inside"] = f.svg()
f = Fig(720, 230, "Concurrent and parallel")
seq = ("main", "T1", "main", "T1", "main", "T1")
for k, t in enumerate(seq): f.box(150 + k * 90, 20, 86, 40, t, "a" if t == "main" else "k")
f.text(75, 45, "1 core", "x")
for j, t in enumerate(("main", "T1")):
    for k in range(3): f.box(150 + k * 90, 110 + j * 48, 86, 40, t, "a" if t == "main" else "k")
f.text(75, 160, "2 cores", "x").text(420, 82, "concurrent: they take turns", "x").text(560, 160, "parallel: at the same moment", "x"); FIG["conc"] = f.svg()
