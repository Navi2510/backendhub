import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 220, "From a whole class to one line")
f.box(20, 30, 200, 130, "own class", "", "class SortByMarks ...").box(260, 55, 200, 80, "anonymous class", "a", "new Comparator<>() ...").box(500, 70, 200, 50, "lambda", "k").arrow(222, 95, 258, 95).arrow(462, 95, 498, 95).text(600, 150, "(a, b) -> a.marks - b.marks", "x").text(360, 195, "the logic is the same each time, only the wrapping gets smaller", "x"); FIG["shrink"] = f.svg()
f = Fig(720, 190, "How Java understands a lambda")
f.box(20, 60, 190, 64, "sort(list, ...)", "a", "list of Student").box(265, 60, 190, 64, "Comparator<Student>", "k", "is expected here").box(510, 60, 190, 64, "compare(a, b)", "a", "its only method").arrow(212, 92, 263, 92).arrow(457, 92, 508, 92).text(605, 150, "so a and b are students", "x"); FIG["target"] = f.svg()
