import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "The sign of compareTo decides who comes first")
for k, (a, b, c) in enumerate((("negative", "a comes first", "a, b"), ("zero", "equal", "same place"), ("positive", "b comes first", "b, a"))):
    f.box(25 + k * 232, 60, 206, 60, a, "k" if k != 1 else "a", b).text(128 + k * 232, 150, c, "x")
f.text(360, 30, "a.compareTo(b)", "x"); FIG["sign"] = f.svg()
