import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 240, "The balance is private and can be reached only through methods")
f.frame(300, 15, 400, 210, "BankAccount").box(530, 90, 145, 60, "balance", "k", "private")
for k, t in enumerate(("deposit()", "withdraw()", "getBalance()")): f.box(325, 45 + k * 58, 140, 46, t, "a", "public").arrow(465, 68 + k * 58, 528, 108 + k * 12)
f.box(20, 60, 130, 56, "user").arrow(150, 88, 323, 88).text(130, 170, "ba.balance = 100000 is an error", "x"); FIG["enc"] = f.svg()
f = Fig(720, 130, "Access grows from private to public")
for k, (t, s) in enumerate((("private", "same class"), ("default", "same package"), ("protected", "package + child class"), ("public", "everyone"))):
    f.box(10 + k * 180, 35, 160, 60, t, "k" if k in (0, 3) else "a", s)
    if k < 3: f.arrow(170 + k * 180, 65, 188 + k * 180, 65)
FIG["access"] = f.svg()
f = Fig(720, 230, "Car and Bike get start from Vehicle")
f.box(270, 15, 180, 60, "Vehicle", "k", "start()").box(90, 145, 200, 60, "Car", "a", "start(), setGear()").box(430, 145, 200, 60, "Bike", "a", "start(), kickStart()").arrow(200, 145, 320, 77, "is-a", -20, 0).arrow(520, 145, 400, 77, "is-a", 20, 0); FIG["isa"] = f.svg()
f = Fig(720, 270, "Three kinds of inheritance that Java classes support")
f.text(95, 25, "single", "x").text(300, 25, "multilevel", "x").text(560, 25, "hierarchical", "x")
f.box(50, 45, 90, 44, "A", "k").box(50, 125, 90, 44, "B", "a").arrow(95, 125, 95, 91)
for k, t in enumerate("ABC"):
    f.box(255, 45 + k * 80, 90, 44, t, "a" if k else "k")
    if k: f.arrow(300, 45 + k * 80, 300, 45 + k * 80 - 34)
f.box(515, 45, 90, 44, "A", "k").box(450, 145, 90, 44, "B", "a").box(580, 145, 90, 44, "C", "a").arrow(500, 145, 545, 91).arrow(620, 145, 575, 91); FIG["types"] = f.svg()
f = Fig(720, 270, "The diamond problem: which show should D take?")
f.box(290, 10, 140, 50, "A", "", "show()").box(110, 105, 140, 50, "B", "a", "its own show()").box(470, 105, 140, 50, "C", "a", "its own show()").box(290, 205, 140, 50, "D", "k", "which show()?")
f.arrow(200, 105, 310, 62).arrow(520, 105, 410, 62).arrow(310, 205, 200, 157).arrow(410, 205, 520, 157); FIG["diamond"] = f.svg()
