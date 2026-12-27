import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "The memory areas of the JVM")
f.box(20, 30, 330, 130, "").box(40, 66, 140, 70, "Heap", "k", "all objects").box(192, 66, 140, 70, "Method area", "k", "class data, static")
f.box(370, 30, 330, 130, "").box(390, 66, 140, 70, "Stack", "a", "running methods").box(542, 66, 140, 70, "PC", "a", "where are we?")
f.text(185, 52, "shared by all threads", "x").text(535, 52, "one for each thread", "x").text(360, 200, "plus: the native method stack, for code in C or C++", "x"); FIG["areas"] = f.svg()
f = Fig(720, 280, "Student s1 = new Student(); s1.name = \"Aditya\";")
f.box(20, 30, 200, 200, "").box(40, 60, 160, 44, "x = 5", "a").box(40, 120, 160, 44, "s1", "a")
f.box(300, 30, 400, 200, "").box(330, 95, 150, 94, "Student", "k", "name, age").box(550, 60, 130, 50, "\"Aditya\"", "a", "string pool")
f.arrow(200, 142, 328, 142, "").arrow(480, 120, 548, 92)
f.text(120, 252, "stack: frame of main", "x").text(500, 252, "heap", "x"); FIG["main"] = f.svg()
f = Fig(720, 230, "A frame comes with the call and goes with the return")
for k, (rows, cap) in enumerate(((["main"], "main runs"), (["main", "add"], "main calls add"), (["main"], "add has returned"))):
    x = 40 + k * 235
    for j, t in enumerate(rows):
        s = {"main": ("a = 10, result = ?", "a = 10, result = ?", "a = 10, result = 30")[k], "add": "x = 10, y = 20, sum = 30"}[t]
        f.box(x, 130 - j * 66, 180, 56, t, "k" if j == len(rows) - 1 else "a", s)
    f.text(x + 90, 214, cap, "x")
f.arrow(222, 158, 272, 158).arrow(457, 158, 507, 158); FIG["frames"] = f.svg()
