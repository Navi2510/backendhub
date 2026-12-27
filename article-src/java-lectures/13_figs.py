import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "What happens in new Student()")
for k, (t, s, y) in enumerate((("new", "takes space on the heap", "a"), ("default values", "null, 0, 0, null", ""), ("Student()", "constructor fills values", "k"), ("s1 =", "address stored in s1", "a"))):
    f.box(10 + k * 180, 70, 160, 64, t, y, s)
    if k < 3: f.arrow(170 + k * 180, 102, 188 + k * 180, 102)
f.text(360, 35, "Student s1 = new Student();", "x"); FIG["new"] = f.svg()
f = Fig(720, 230, "Each constructor calls the next bigger one")
for k, t in enumerate(("()", "(name)", "(name, age)", "(+ rollNo)", "(+ college)")):
    f.box(10 + k * 144, 70, 122, 60, t, "k" if k == 4 else "a", "sets values" if k == 4 else "")
    if k < 4: f.arrow(132 + k * 144, 88, 152 + k * 144, 88).arrow(152 + k * 144, 114, 134 + k * 144, 114)
    f.text(71 + k * 144, 160, ("last", "4th", "3rd", "2nd", "first")[k] + " to print")
f.text(360, 40, "this(...) calls go to the right, the prints happen on the way back", "x"); FIG["chain"] = f.svg()
