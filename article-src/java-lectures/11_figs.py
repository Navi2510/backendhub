import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 170, "A function takes input, does some work and gives output")
f.box(20, 55, 130, 60, "4, 5", "", "input").box(270, 45, 180, 80, "sum(a, b)", "k", "a + b").box(570, 55, 130, 60, "9", "a", "output").arrow(150, 85, 268, 85, "arguments").arrow(450, 85, 568, 85, "return"); FIG["fn"] = f.svg()
f = Fig(720, 250, "Calls go down one by one and return in the reverse order")
for k, (n, p) in enumerate((("main", "4. Bye"), ("fun1", "3. Hi"), ("fun2", "2. Hello"), ("fun3", "1. How are you?"))):
    f.box(10 + k * 182, 60, 140, 60, n + "()", "k" if k == 3 else "a").text(80 + k * 182, 150, p, "x")
    if k < 3: f.arrow(150 + k * 182, 78, 190 + k * 182, 78).arrow(190 + k * 182, 104, 152 + k * 182, 104)
f.text(360, 35, "calls go this way, and come back after the work").text(360, 205, "what each one prints, in order of printing"); FIG["chain"] = f.svg()
f = Fig(720, 220, "printNum(5) goes down to printNum(0) and prints on the way back")
for k in range(6):
    f.box(10 + k * 118, 60, 92, 56, f"n = {5-k}", "k" if k == 5 else "a", "base case" if k == 5 else "")
    if k < 5: f.arrow(102 + k * 118, 75, 126 + k * 118, 75).arrow(126 + k * 118, 101, 104 + k * 118, 101).text(56 + k * 118, 150, f"prints {5-k}", "x")
f.text(360, 35, "going down: printNum(n - 1)").text(360, 190, "coming back: 1, 2, 3, 4, 5"); FIG["down"] = f.svg()
f = Fig(720, 320, "The calls of fib(4) make a tree")
N = {"4": (360, 20, 5), "3": (210, 95, 3), "2b": (520, 95, 2), "2a": (110, 170, 2), "1a": (300, 170, 1), "1b": (450, 170, 1), "0b": (590, 170, 1), "1c": (50, 245, 1), "0a": (180, 245, 1)}
for a, b in (("4", "3"), ("4", "2b"), ("3", "2a"), ("3", "1a"), ("2b", "1b"), ("2b", "0b"), ("2a", "1c"), ("2a", "0a")): f.arrow(N[a][0], N[a][1] + 50, N[b][0], N[b][1] - 2)
for k, (x, y, v) in N.items(): f.box(x - 46, y, 92, 50, f"fib({k[0]})", "k" if k[0] in "01" else "a", f"gives {v}")
FIG["tree"] = f.svg()
