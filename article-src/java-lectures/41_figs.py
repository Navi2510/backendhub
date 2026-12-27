import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "An Optional is a box: with a value or empty")
f.box(60, 30, 250, 110, "").box(110, 58, 150, 54, "\"Aditya\"", "k").text(185, 168, "present", "x")
f.box(410, 30, 250, 110, "").box(460, 58, 150, 54, "", "o").text(535, 90, "nothing", "x").text(535, 168, "empty", "x"); FIG["box"] = f.svg()
f = Fig(720, 210, "map goes on as long as a value is there")
for k, (t, s) in enumerate((("User", ""), ("Address", ""), ("\"Delhi\"", ""), ("printed", ""))):
    f.box(20 + k * 180, 24, 130, 48, t, "k" if k == 3 else "a")
    if k: f.arrow(152 + (k - 1) * 180, 48, 198 + (k - 1) * 180, 48, ("map", "map", "")[k - 1], 0, -8)
for k, t in enumerate(("User", "empty", "empty", "no city")):
    f.box(20 + k * 180, 124, 130, 48, t, "a" if k == 0 else "o")
    if k: f.arrow(152 + (k - 1) * 180, 148, 198 + (k - 1) * 180, 148)
f.text(360, 200, "below: the address is missing, and the rest is skipped", "x"); FIG["chain"] = f.svg()
