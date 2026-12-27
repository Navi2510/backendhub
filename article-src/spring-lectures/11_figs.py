import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "The way of a request through the layers")
for k, (t, s, c) in enumerate((("Postman", "client", ""), ("Controller", "HTTP", "a"), ("Service", "rules", "a"), ("Repository", "database access", "a"), ("MySQL", "table", "k"))):
    x = 12 + k * 142
    f.box(x, 50, 124, 62, t, c, s)
    if k: f.arrow(x - 16, 68, x - 3, 68).arrow(x - 3, 96, x - 16, 96)
f.box(160, 160, 400, 48, "Student (entity) travels through all of them", "o").arrow(220, 158, 220, 116).arrow(360, 158, 360, 116).arrow(500, 158, 500, 116); FIG["layers"] = f.svg()
f = Fig(720, 200, "One object becomes one row")
f.box(20, 40, 260, 110, "Student object", "a", "name = Aditya, age = 28").arrow(282, 95, 418, 95, "ORM", 0, -10).box(420, 40, 280, 110, "row in the table student", "k", "1 | Aditya | 28").text(150, 180, "class = table", "x").text(560, 180, "field = column", "x"); FIG["orm"] = f.svg()
