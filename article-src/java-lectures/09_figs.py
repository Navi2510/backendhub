import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
def cells(f, x, y, vals, w=64, kind="a", idx=True):
    for k, v in enumerate(vals):
        f.box(x + k * w, y, w - 4, 44, v, kind)
        if idx: f.text(x + k * w + w / 2 - 2, y + 62, str(k))
f = Fig(720, 210, "Three separate variables compared with one array of three")
f.text(150, 25, "three variables", "x").text(520, 25, "one array", "x")
for k, y in enumerate((45, 95, 145)): f.box(150, y, 80, 40, str(101 + k)).text(135, y + 25, f"rollNum{k+1}", "", "end")
f.text(410, 95, "rollNums", "x", "end"); cells(f, 425, 68, ("101", "102", "103"), 76); f.text(537, 160, "index starts from 0"); FIG["array"] = f.svg()
f = Fig(720, 270, "The marks table as rows and columns")
for k, t in enumerate(("Hindi, col 0", "English, col 1", "CSE, col 2")): f.text(275 + k * 140, 25, t)
for r, vals in enumerate(((50, 30, 90), (60, 40, 80), (70, 50, 70))):
    f.text(190, 65 + r * 75, f"S{r+1}, row {r}", "x", "end")
    for c, v in enumerate(vals): f.box(210 + c * 140, 38 + r * 75, 130, 62, str(v), "a", f"[{r}][{c}]")
FIG["matrix"] = f.svg()
def mem(rows, label):
    f = Fig(720, 280, label); f.text(20, 47, "marks", "x", "start")
    for r in range(3): f.box(230 + r * 90, 22, 86, 46, f"marks[{r}]", "k")
    tot = 0
    for r, vals in enumerate(rows):
        x = 20 + r * 240
        cells(f, x, 160, vals, 62); f.arrow(273 + r * 90, 68, x + len(vals) * 31, 158).text(x + len(vals) * 31, 252, f"marks[{r}]", "x")
    return f.svg()
FIG["memory"] = mem((("50", "30", "90"), ("60", "40", "80"), ("70", "50", "70")), "In memory a 2-D array is an array whose elements are arrays")
FIG["jagged"] = mem((("23",), ("24", "90"), ("12", "78", "45")), "Rows of different lengths")
