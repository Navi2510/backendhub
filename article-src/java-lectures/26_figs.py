import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "substring 1 to 4 takes the letters at 1, 2 and 3")
for k, c in enumerate("Aditya"): f.box(130 + k * 78, 40, 68, 54, c, "k" if 1 <= k <= 3 else "a").text(164 + k * 78, 118, str(k))
f.text(360, 160, "substring(1, 4) = dit: 1 is included, 4 is not", "x"); FIG["sub"] = f.svg()
f = Fig(720, 220, "A StringBuilder has free places and moves to a bigger array when they are used up")
f.text(20, 28, "length 4, capacity 16", "x", "start")
for k in range(16): f.box(20 + k * 42, 42, 38, 44, "java"[k] if k < 4 else "", "a" if k < 4 else "o")
f.arrow(360, 92, 360, 140, "full: new size = 16 × 2 + 2", 105, 4).box(20, 145, 300, 48, "old letters are copied", "a").box(324, 145, 376, 48, "free places, capacity 34", "o"); FIG["cap"] = f.svg()
f = Fig(720, 220, "Which string class to use")
f.box(270, 10, 180, 50, "Will the text change?", "k").box(30, 140, 180, 56, "String", "a", "no").box(270, 140, 180, 56, "StringBuilder", "a", "yes, one thread").box(510, 140, 180, 56, "StringBuffer", "a", "yes, many threads").arrow(300, 60, 130, 138).arrow(360, 60, 360, 138).arrow(420, 60, 590, 138); FIG["which"] = f.svg()
