import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "Two variables are two named containers in memory")
f.text(90, 72, "firstNum", "x").text(90, 152, "secondNum", "x").arrow(135, 67, 208, 67).arrow(145, 147, 208, 147)
f.box(210, 40, 90, 54, "4", "a").box(210, 120, 90, 54, "3", "a").text(255, 30, "container")
f.arrow(300, 67, 418, 98).arrow(300, 147, 418, 112).box(420, 75, 150, 60, "4 + 3", "", "calculation").arrow(570, 105, 628, 105).box(630, 75, 80, 60, "7", "k"); FIG["var"] = f.svg()
f = Fig(720, 130, "Parts of a declaration: data type, identifier, literal, semicolon")
for x, w, t, n in ((60, 110, "int", "data type"), (190, 170, "firstNum", "identifier"), (380, 60, "=", ""), (460, 110, "10", "literal"), (590, 60, ";", "line ends")):
    f.box(x, 25, w, 52, t, "a" if n in ("data type", "literal") else ""); f.text(x + w / 2, 103, n, "x") if n else None
FIG["decl"] = f.svg()
f = Fig(720, 300, "Data types are primitive or non-primitive; primitive has four groups")
f.box(290, 10, 140, 46, "Data types", "k").box(130, 90, 140, 46, "Primitive", "a").box(450, 90, 150, 46, "Non-primitive", "", "").arrow(330, 56, 210, 88).arrow(390, 56, 520, 88).text(525, 158, "later, with OOP")
for k, (t, s) in enumerate((("Integers", "byte short int long"), ("Real numbers", "float double"), ("Characters", "char"), ("Boolean", "boolean"))):
    x = 10 + k * 178; f.box(x, 205, 165, 66, t, "", s); f.arrow(200, 136, x + 82, 203)
FIG["types"] = f.svg()
f = Fig(720, 190, "The number 10 in 8 bits is 00001010")
for k, (p, b) in enumerate(zip((128, 64, 32, 16, 8, 4, 2, 1), "00001010")):
    x = 40 + k * 80; f.text(x + 32, 30, str(p)).box(x, 45, 64, 56, b, "k" if b == "1" else "")
f.text(360, 140, "8 + 2 = 10", "x").text(360, 168, "Each place is double the one on its right"); FIG["bits"] = f.svg()
f = Fig(720, 150, "A character is changed to a number, and the number is stored in binary")
f.box(20, 45, 100, 60, "'A'", "k").box(270, 45, 120, 60, "65", "a", "Unicode value").box(540, 45, 160, 60, "1000001", "", "in the container").arrow(120, 75, 268, 75, "look in the table").arrow(390, 75, 538, 75, "to binary"); FIG["char"] = f.svg()
