import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 340, "The family of everything that can be thrown")
f.box(290, 8, 150, 40, "Throwable", "a").box(90, 88, 150, 40, "Error", "o").box(400, 88, 170, 40, "Exception", "a")
f.arrow(330, 48, 180, 86).arrow(400, 48, 480, 86)
f.box(260, 168, 190, 44, "RuntimeException", "k", "unchecked").box(520, 168, 180, 44, "all the others", "a", "checked")
f.arrow(460, 128, 370, 166).arrow(510, 128, 600, 166)
for k, t in enumerate(("NullPointer", "Arithmetic", "IndexOutOfBounds", "IllegalArgument")): f.text(355, 238 + k * 24, t + "Exception", "x")
for k, t in enumerate(("IOException", "SQLException", "ClassNotFoundException")): f.text(610, 238 + k * 24, t, "x")
for k, t in enumerate(("OutOfMemoryError", "StackOverflowError")): f.text(165, 158 + k * 24, t, "x")
FIG["tree"] = f.svg()
