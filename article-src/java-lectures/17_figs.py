import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "The driver sees only simple controls, the engine is hidden")
f.box(20, 75, 130, 60, "driver").frame(240, 20, 460, 180, "car").arrow(150, 105, 263, 105)
for k, t in enumerate(("steering", "brake", "accelerator")): f.box(265, 48 + k * 48, 140, 42, t, "a")
f.box(500, 60, 170, 110, "engine, gears, wires", "o", "hidden").arrow(405, 115, 498, 115); FIG["idea"] = f.svg()
f = Fig(720, 230, "One reference type, two ways of doing the work")
f.box(255, 10, 210, 62, "Car", "k", "what: accelerate()").box(70, 145, 230, 62, "FuelCar", "a", "how: burn fuel").box(420, 145, 230, 62, "ElectricCar", "a", "how: send current").arrow(185, 145, 310, 74).arrow(535, 145, 410, 74); FIG["car"] = f.svg()
f = Fig(720, 210, "The same call runs a different method for a different object")
f.box(20, 75, 130, 60, "a.run()", "k")
for k, (t, s) in enumerate((("new Dog()", "four legs"), ("new Duck()", "two legs"), ("new Human()", "2 km/h"))): f.box(420, 12 + k * 64, 220, 54, t, "a", s).arrow(150, 105, 418, 39 + k * 64)
FIG["poly"] = f.svg()
