import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "The getter hands out the real college object")
f.frame(20, 15, 170, 200, "stack").frame(320, 15, 380, 200, "heap")
f.box(45, 55, 120, 44, "s1", "k").box(30, 145, 150, 44, "getCollege()", "o").box(350, 50, 140, 54, "Student", "a", "college").box(520, 137, 160, 60, "College", "a", "IIT Bombay")
f.arrow(165, 77, 348, 77).arrow(440, 104, 520, 150).arrow(180, 167, 518, 167, "same object", -20, -8); FIG["leak"] = f.svg()
f = Fig(720, 230, "The getter hands out a copy so the real college stays safe")
f.frame(20, 15, 170, 200, "stack").frame(320, 15, 380, 200, "heap")
f.box(45, 55, 120, 44, "s1", "k").box(30, 145, 150, 44, "getCollege()", "o").box(340, 50, 130, 54, "Student", "a", "college").box(530, 47, 155, 60, "College", "k", "IIT Guwahati").box(440, 137, 180, 60, "copy of College", "o", "IIT Bombay")
f.arrow(165, 77, 338, 77).arrow(470, 77, 528, 77).arrow(180, 167, 438, 167); FIG["safe"] = f.svg()
