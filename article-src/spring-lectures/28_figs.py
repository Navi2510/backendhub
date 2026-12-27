import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "The layers, from your code down to the database")
x = 14
for t, s, c, w in (("Your code", "", "", 110), ("JPA", "only interfaces", "a", 130), ("Hibernate", "does the work", "k", 140), ("JDBC", "and the driver", "a", 130), ("MySQL", "", "", 100)):
    f.box(x, 50, w, 66, t, c, s)
    if t != "MySQL": f.arrow(x + w + 2, 83, x + w + 20, 83)
    x += w + 21
FIG["layers"] = f.svg()
f = Fig(720, 220, "An embedded address and a collection")
f.box(14, 20, 300, 180, "", "").text(164, 46, "students", "x").box(34, 62, 260, 36, "id | name | email", "a").box(34, 106, 260, 36, "current_city | current_pin_code", "k").box(34, 150, 260, 36, "city | pin_code", "k")
f.box(440, 50, 260, 120, "", "").text(570, 76, "student_skills", "x").box(460, 92, 220, 30, "1 | Java", "a").box(460, 128, 220, 30, "1 | Spring Boot", "a").arrow(438, 110, 316, 82, "student_id", 6, -10); FIG["embed"] = f.svg()
