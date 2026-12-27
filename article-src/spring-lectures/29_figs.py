import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "Between your code and the database lies the persistence context")
f.box(14, 60, 130, 70, "Your code", "").arrow(146, 95, 208, 95).box(210, 60, 150, 70, "EntityManager", "a", "the counter").arrow(362, 95, 414, 95).box(416, 40, 170, 110, "Persistence context", "k", "the desk").arrow(588, 95, 630, 95).box(632, 60, 78, 70, "MySQL", ""); FIG["desk"] = f.svg()
f = Fig(720, 330, "The four states of an object")
f.box(270, 14, 180, 54, "Transient", "", "new Student()").box(270, 134, 180, 60, "Managed", "k", "watched").box(20, 256, 180, 60, "Detached", "a", "no longer watched").box(520, 256, 180, 60, "Removed", "a", "will be deleted")
f.arrow(360, 70, 360, 132, "persist", 30, 4).arrow(300, 196, 170, 254, "detach, clear, end", -76, 0).arrow(420, 196, 550, 254, "remove", 30, 0).arrow(202, 290, 330, 196, "merge", 34, 20).box(520, 137, 180, 54, "Database", "").arrow(518, 164, 452, 164, "find", 0, -8); FIG["states"] = f.svg()
