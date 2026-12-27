import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "flatMap makes one stream out of many lists")
f.box(30, 60, 260, 80, "").box(45, 75, 110, 50, "[1, 2]", "a").box(165, 75, 110, 50, "[3, 4]", "a").arrow(295, 100, 425, 100, "flatMap", 0, -8)
for k in range(4): f.box(435 + k * 66, 75, 58, 50, str(k + 1), "k")
f.text(160, 170, "two elements, each is a list", "x").text(565, 170, "four elements", "x"); FIG["flat"] = f.svg()
f = Fig(720, 200, "reduce folds the elements together step by step")
for k, (a, b) in enumerate(((0, 1), (1, 13), (14, 11), (25, 9))):
    f.box(20 + k * 160, 60, 60, 50, str(a), "k").text(94 + k * 160, 92, "+", "x").box(108 + k * 160, 60, 52, 50, str(b), "a")
    f.arrow(162 + k * 160, 85, 178 + k * 160, 85)
f.box(660, 60, 50, 50, "34", "k").text(50, 135, "identity", "x"); FIG["reduce"] = f.svg()
