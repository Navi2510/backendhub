import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "A Student object takes 32 bytes")
f.box(10, 60, 170, 60, "mark word", "k", "8 bytes").box(184, 60, 90, 60, "class ptr", "k", "4 bytes")
for k, t in enumerate(("name", "age", "rollNo", "college")): f.box(278 + k * 87, 60, 83, 60, t, "a", "4 bytes")
f.box(626, 60, 84, 60, "padding", "o", "4 bytes").text(142, 40, "header, 12 bytes", "x").text(450, 40, "fields, 16 bytes", "x").text(360, 160, "12 + 16 + 4 = 32 bytes", "x"); FIG["size"] = f.svg()
f = Fig(720, 250, "Passing an int copies the value, passing a reference copies the address")
f.text(150, 22, "int", "x").text(510, 22, "object", "x")
f.box(30, 45, 100, 54, "x = 4", "a", "in main").box(180, 45, 110, 54, "x = 14", "", "in addTen").arrow(130, 72, 178, 72, "copy").text(155, 140, "two boxes, main's x does not change")
f.box(380, 45, 100, 54, "r1", "a", "in main").box(560, 45, 100, 54, "r", "", "in addTen").arrow(480, 72, 558, 72, "copy").box(440, 165, 160, 56, "x = 14, y = 15", "k", "one object").arrow(430, 99, 495, 163).arrow(610, 99, 545, 163); FIG["call"] = f.svg()
f = Fig(720, 230, "r1 and r3 share one object, r2 has its own")
f.frame(15, 15, 160, 200, "stack").frame(280, 15, 420, 200, "heap")
for k, n in enumerate(("r1", "r3", "r2")): f.box(45, 45 + k * 56, 100, 44, n, "k" if k < 2 else "a")
f.box(420, 45, 180, 60, "x = 14, y = 5", "k", "first object").box(420, 140, 180, 60, "x = 4, y = 5", "a", "new object").arrow(145, 67, 418, 67).arrow(145, 123, 418, 90).arrow(145, 179, 418, 172); FIG["copy"] = f.svg()
