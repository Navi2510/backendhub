import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "Dog is a child of Animal but List of Dog is not a child of List of Animal")
f.box(80, 20, 170, 54, "Animal", "k").box(80, 135, 170, 54, "Dog", "a").arrow(165, 135, 165, 76, "is-a", 24, 4)
f.box(430, 20, 220, 54, "List<Animal>", "k").box(430, 135, 220, 54, "List<Dog>", "a").text(540, 110, "no relation", "x"); FIG["inv"] = f.svg()
f = Fig(720, 260, "extends allows Animal and below, super allows Animal and above")
f.box(260, 10, 180, 50, "Object").box(260, 100, 180, 50, "Animal", "k").box(170, 195, 150, 50, "Dog", "a").box(380, 195, 150, 50, "Cat", "a").arrow(350, 100, 350, 62).arrow(250, 195, 320, 152).arrow(450, 195, 380, 152)
f.text(590, 40, "? super Animal: up", "x").text(620, 225, "? extends Animal: down", "x"); FIG["pecs"] = f.svg()
f = Fig(720, 150, "The compiler checks the types and then removes them")
for k, (t, s) in enumerate((("Box<Integer>", "Box.java"), ("javac", "checks, then erases"), ("Box, Object value", "Box.class for the JVM"))):
    f.box(15 + k * 240, 45, 205, 60, t, "k" if k == 1 else "a", s)
    if k < 2: f.arrow(220 + k * 240, 75, 253 + k * 240, 75)
FIG["erase"] = f.svg()
