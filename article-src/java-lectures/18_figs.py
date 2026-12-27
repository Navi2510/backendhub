import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "Autoboxing puts an int in an Integer object, unboxing takes it out")
f.box(60, 55, 130, 62, "10", "k", "int").frame(480, 25, 190, 125, "Integer object").box(510, 70, 130, 60, "10", "a", "value")
f.arrow(190, 72, 478, 72, "autoboxing: valueOf", 0, -6).arrow(478, 104, 190, 104, "unboxing: intValue", 0, 20); FIG["box"] = f.svg()
f = Fig(720, 250, "Two objects for 200, one shared object for 100")
f.frame(20, 15, 190, 220, "stack").frame(330, 15, 370, 220, "heap")
for k, (t, y) in enumerate((("a", 52), ("b", 96), ("p", 140), ("q", 184))): f.box(60, y, 100, 38, t, "k")
f.box(420, 52, 160, 38, "200", "a").box(420, 96, 160, 38, "200", "a").box(420, 155, 160, 50, "100", "o", "from the cache")
f.arrow(160, 71, 418, 71).arrow(160, 115, 418, 115).arrow(160, 159, 418, 174).arrow(160, 203, 418, 188); FIG["cache"] = f.svg()
