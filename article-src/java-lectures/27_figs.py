import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Going up is always safe, coming down needs a check")
f.box(270, 15, 180, 56, "Object", "k", "general").box(270, 160, 180, 56, "String", "a", "specific").arrow(310, 160, 310, 73).arrow(410, 71, 410, 158).text(175, 122, "upcasting: automatic", "x").text(560, 122, "downcasting: (String) obj", "x"); FIG["cast"] = f.svg()
f = Fig(720, 210, "One generic class, a different type each time")
f.box(20, 75, 170, 60, "class Box<T>", "k", "T value")
for k, (a, b) in enumerate((("Box<Integer>", "Integer value"), ("Box<String>", "String value"), ("Box<Boolean>", "Boolean value"))): f.box(440, 12 + k * 66, 220, 54, a, "a", b).arrow(190, 105, 438, 39 + k * 66)
FIG["box"] = f.svg()
f = Fig(720, 210, "T extends Number accepts only number types")
f.frame(20, 15, 430, 180, "T extends Number").box(150, 45, 160, 46, "Number", "k")
for k, t in enumerate(("Integer", "Double", "Float")): f.box(40 + k * 135, 130, 120, 46, t, "a").arrow(100 + k * 135, 130, 200 + k * 30, 93)
f.box(520, 50, 160, 46, "String", "o").box(520, 120, 160, 46, "Boolean", "o"); FIG["bound"] = f.svg()
