import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "One JAR, several environments")
f.box(20, 80, 180, 66, "app.jar", "k", "the same everywhere")
for k, (t, s) in enumerate((("dev", "test database, port 9090"), ("stage", "nearly like prod"), ("prod", "real users, port 8191"))):
    f.box(430, 14 + k * 70, 270, 56, t, "a", s).arrow(202, 112, 428, 42 + k * 70)
FIG["env"] = f.svg()
f = Fig(720, 190, "The profile file lies on top of the common one")
f.box(14, 20, 250, 60, "application.properties", "", "always").box(14, 110, 250, 60, "application-dev.properties", "a", "only with profile dev").arrow(266, 50, 428, 85).arrow(266, 140, 428, 105, "wins", 0, 22).box(430, 62, 270, 66, "final values", "k"); FIG["merge"] = f.svg()
