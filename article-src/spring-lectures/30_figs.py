import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "Many students, one department")
f.text(160, 26, "student", "x").text(560, 26, "department", "x")
for k, t in enumerate(("1 | Adity | 101", "2 | Rohit | 102", "3 | Sohan | 101")): f.box(40, 40 + k * 56, 240, 44, t, "a")
for k, t in enumerate(("101 | CSE", "102 | Physics")): f.box(470, 56 + k * 70, 180, 48, t, "k")
f.arrow(282, 62, 468, 76).arrow(282, 118, 468, 148).arrow(282, 174, 468, 90, "department_id", 40, 40); FIG["fk"] = f.svg()
f = Fig(720, 230, "Many to many needs a table in the middle")
f.text(110, 26, "student", "x").text(360, 26, "student_course", "x").text(610, 26, "course", "x")
for k, t in enumerate(("1 | Adity", "2 | Rohit")): f.box(30, 56 + k * 80, 160, 48, t, "a")
for k, t in enumerate(("1 | 101", "1 | 102", "2 | 101")): f.box(290, 40 + k * 60, 140, 46, t, "k")
for k, t in enumerate(("101 | Spring", "102 | Maths")): f.box(530, 56 + k * 80, 160, 48, t, "a")
f.arrow(288, 62, 192, 76).arrow(288, 122, 192, 86).arrow(288, 182, 192, 162).arrow(432, 62, 528, 76).arrow(432, 122, 528, 156).arrow(432, 182, 528, 92); FIG["join"] = f.svg()
