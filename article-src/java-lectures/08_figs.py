import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "while checks first, do-while runs the body first")
f.text(150, 25, "while", "x").box(70, 45, 160, 52, "check condition", "a").box(70, 160, 160, 52, "body").arrow(120, 97, 120, 158, "true", -28, 4).arrow(180, 160, 180, 99).arrow(230, 71, 300, 71, "false").text(330, 75, "out")
f.text(500, 25, "do-while", "x").box(420, 45, 160, 52, "body").box(420, 160, 160, 52, "check condition", "a").arrow(470, 97, 470, 158).arrow(530, 160, 530, 99, "true", 28, 4).arrow(580, 186, 650, 186, "false").text(680, 190, "out"); FIG["while"] = f.svg()
f = Fig(720, 240, "The order of steps in a for loop")
f.box(10, 40, 130, 56, "int i = 1", "", "1. only once").box(220, 40, 150, 56, "i <= 10", "a", "2. check").box(470, 40, 130, 56, "body", "k", "3. if true").box(345, 155, 150, 56, "i++", "", "4. update")
f.arrow(140, 68, 218, 68).arrow(370, 68, 468, 68, "true").arrow(535, 96, 470, 153).arrow(370, 153, 305, 98).arrow(250, 96, 170, 160, "false", -22, 0).text(140, 180, "out of the loop"); FIG["for"] = f.svg()
f = Fig(720, 210, "For every round of the outer loop the inner loop runs fully")
f.text(10, 50, "outer i", "x", "start").text(10, 140, "inner j", "x", "start")
for k in range(5): f.box(100 + k * 122, 20, 105, 50, f"i = {k+1}", "k").box(100 + k * 122, 110, 105, 50, "j = 1 to 5", "a").arrow(152 + k * 122, 70, 152 + k * 122, 108)
f.text(405, 190, "5 x 5 = 25 rounds in all", "x"); FIG["nested"] = f.svg()
f = Fig(720, 230, "break leaves the loop, continue goes to the next round")
for x, t, a, b in ((20, "break", "code after it", "out of the loop"), (380, "continue", "code after it", "next round")):
    f.frame(x, 20, 320, 190, "loop").box(x + 20, 50, 130, 50, t, "k").box(x + 20, 140, 130, 46, a, "o", "skipped").box(x + 200, 50, 105, 50, b.split(" ")[0] + " " + b.split(" ")[1] if t == "continue" else "exit", "a").arrow(x + 150, 75, x + 198, 75)
FIG["jump"] = f.svg()
