import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "One person has many roles and the program takes only the part it needs")
f.box(280, 15, 160, 50, "Human", "k")
for x, t, s, k in ((30, "Student", "roll no, college", "a"), (280, "Son or daughter", "parents, home", ""), (530, "Employee", "employee id, salary", "")): f.box(x, 130, 160, 60, t, k, s).arrow(360, 65, x + 80, 128)
f.text(110, 220, "a college app needs only this", "x"); FIG["roles"] = f.svg()
f = Fig(720, 280, "Reference variables on the stack point to objects on the heap")
f.frame(15, 20, 170, 240, "stack").frame(250, 20, 455, 240, "heap")
for k, (n, v) in enumerate((("s1", ("Aditya", "28", "101", "IIT G")), ("s2", ("Rohit", "28", "102", "IIT G")))):
    y = 60 + k * 100; f.box(40, y, 120, 54, n, "k", "address").arrow(160, y + 27, 268, y + 27)
    for j, (a, b) in enumerate(zip(("name", "age", "rollNo", "college"), v)): f.box(272 + j * 105, y, 100, 54, b, "a", a)
FIG["heap"] = f.svg()
f = Fig(720, 240, "A real student becomes a digital student with data and behaviour")
f.box(20, 80, 170, 70, "Real student", "k").arrow(190, 115, 298, 115, "copy into code").frame(300, 15, 400, 210, "class Student")
f.box(325, 50, 350, 66, "name, age, rollNo, college", "a", "characteristics: variables").box(325, 140, 350, 66, "markAttendance(), print()", "a", "behaviour: functions"); FIG["class"] = f.svg()
