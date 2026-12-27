import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "Widening goes from a smaller type to a bigger one, narrowing goes the other way")
xs = (10, 160, 310, 460, 610); 
for x, t, s in zip(xs, ("byte", "short", "int", "long", ""), ("8 bits", "16 bits", "32 bits", "64 bits", "")):
    if t: f.box(x, 70, 100, 60, t, "a", s)
for x in xs[:3]: f.arrow(x + 100, 90, x + 148, 90).arrow(x + 148, 112, x + 102, 112)
f.text(285, 45, "widening: Java does it by itself", "x").text(285, 165, "narrowing: you must cast", "x").box(600, 70, 100, 60, "int", "", "32 bits").text(650, 45, "char is 16 bits").text(650, 165, "so char fits in int"); FIG["wide"] = f.svg()
f = Fig(720, 220, "Casting 300 to a byte keeps only the last 8 bits")
for k, t in enumerate(("00000000", "00000000", "00000001", "00101100")): f.box(20 + k * 172, 30, 160, 56, t, "a" if k == 3 else "", )
f.text(360, 18, "int i = 300, 32 bits").arrow(616, 86, 616, 138).box(536, 140, 160, 56, "00101100", "k", "byte b = 44").text(280, 165, "these 24 bits are thrown away", "x"); FIG["cut"] = f.svg()
f = Fig(720, 200, "b * 2 is calculated in int, so the answer is an int")
f.box(10, 60, 120, 64, "b = 50", "", "byte").box(190, 60, 120, 64, "50", "a", "int").box(370, 60, 130, 64, "50 * 2 = 100", "a", "int").box(590, 60, 120, 64, "b", "k", "byte")
f.arrow(130, 92, 188, 92, "promoted").arrow(310, 92, 368, 92).arrow(500, 92, 588, 92, "needs a cast"); FIG["promo"] = f.svg()
