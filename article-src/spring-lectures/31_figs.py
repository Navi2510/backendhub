import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "One object, and half the database hangs on it")
f.box(14, 84, 110, 56, "Student", "k").box(210, 14, 130, 50, "Department", "a").box(210, 86, 130, 50, "Profile", "a").box(210, 158, 130, 50, "Courses", "a").box(430, 14, 120, 50, "Teachers", "").box(430, 158, 120, 50, "Instructors", "").box(620, 14, 88, 50, "...", "").box(620, 158, 88, 50, "...", "")
f.arrow(126, 100, 208, 44).arrow(126, 112, 208, 111).arrow(126, 126, 208, 178).arrow(342, 39, 428, 39).arrow(342, 183, 428, 183).arrow(552, 39, 618, 39).arrow(552, 183, 618, 183); FIG["graph"] = f.svg()
f = Fig(720, 230, "N + 1 queries, or one")
f.text(180, 26, "lazy, in a loop", "x").text(540, 26, "with JOIN FETCH", "x")
f.box(30, 40, 300, 40, "SELECT all students", "k")
for k, t in enumerate(("SELECT department 1", "SELECT department 2", "SELECT department 3 ...")): f.box(60, 90 + k * 44, 270, 36, t, "a")
f.box(390, 90, 300, 60, "SELECT students", "k", "together with their departments"); FIG["n1"] = f.svg()
