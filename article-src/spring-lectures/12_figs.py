import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "What does save do?")
f.box(20, 65, 150, 60, "save(student)", "k").arrow(172, 95, 238, 95).box(240, 65, 210, 60, "is there a row with this id?", "a").arrow(452, 80, 538, 45, "no", 0, -8).arrow(452, 110, 538, 145, "yes", 0, 20).box(540, 15, 160, 56, "INSERT", "a", "new row").box(540, 118, 160, 56, "UPDATE", "a", "change the row"); FIG["save"] = f.svg()
f = Fig(720, 150, "The parts of the database address")
x = 14
for t, s, w in (("jdbc:mysql://", "which kind", 150), ("localhost", "which computer", 130), (":3306", "port of MySQL", 120), ("/student_crud_db", "which database", 210)):
    f.box(x, 40, w, 64, t, "a", s); x += w + 14
FIG["url"] = f.svg()
