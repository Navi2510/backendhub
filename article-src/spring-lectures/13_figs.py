import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Hard delete and soft delete")
f.text(175, 24, "hard delete", "x").box(30, 40, 290, 46, "1 | Aditya", "a").box(30, 96, 290, 46, "the row of Rohit is gone", "o").text(175, 180, "DELETE", "x")
f.text(545, 24, "soft delete", "x").box(400, 40, 290, 46, "1 | Aditya | deleted 0", "a").box(400, 96, 290, 46, "2 | Rohit | deleted 1", "k").text(545, 180, "UPDATE: only the mark changes", "x"); FIG["two"] = f.svg()
f = Fig(720, 150, "Spring reads the name of the method")
x = 14
for t, s, w, c in (("findBy", "SELECT ... WHERE", 150, "k"), ("Id", "id = ?", 110, "a"), ("And", "AND", 90, ""), ("Deleted", "deleted", 140, "a"), ("False", "= false", 130, "a")):
    f.box(x, 40, w, 66, t, c, s); x += w + 14
FIG["name"] = f.svg()
