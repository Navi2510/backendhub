import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 260, "Four constants, four objects, and variables only point to them")
f.frame(300, 15, 400, 230, "Direction objects in the heap")
for k, t in enumerate(("NORTH", "SOUTH", "EAST", "WEST")): f.box(430, 50 + k * 48, 150, 40, t, "a")
f.box(40, 50, 110, 40, "d1", "k").box(40, 98, 110, 40, "d3", "k").box(40, 170, 110, 40, "d2", "k").arrow(150, 70, 428, 66).arrow(150, 118, 428, 76).arrow(150, 190, 428, 120); FIG["objs"] = f.svg()
f = Fig(720, 250, "Each direction has its own degree and its own move")
f.box(290, 95, 140, 56, "Direction", "k", "move()").box(290, 8, 140, 52, "NORTH 0", "a", "y + 1").box(290, 190, 140, 52, "SOUTH 180", "a", "y - 1").box(530, 97, 140, 52, "EAST 90", "a", "x + 1").box(50, 97, 140, 52, "WEST 270", "a", "x - 1")
f.arrow(360, 95, 360, 62).arrow(360, 151, 360, 188).arrow(430, 123, 528, 123).arrow(290, 123, 192, 123); FIG["dir"] = f.svg()
