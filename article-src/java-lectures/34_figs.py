import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 330, "The Set family")
f.box(270, 8, 180, 40, "Collection").box(290, 74, 140, 44, "Set", "k").arrow(360, 74, 360, 50)
f.box(90, 150, 170, 44, "HashSet", "a").box(80, 230, 190, 44, "LinkedHashSet", "a").box(440, 150, 190, 44, "SortedSet", "o", "interface").box(440, 215, 190, 44, "NavigableSet", "o", "interface").box(450, 280, 170, 42, "TreeSet", "a").arrow(190, 150, 310, 120).arrow(175, 230, 175, 196).arrow(520, 150, 410, 120).arrow(535, 215, 535, 196).arrow(535, 280, 535, 261); FIG["fam"] = f.svg()
f = Fig(720, 210, "The four questions around 80")
for k, v in enumerate((10, 23, 50, 80, 90)): f.box(90 + k * 112, 80, 92, 48, str(v), "k" if v == 80 else "a")
f.text(360, 60, "lower(80)", "x").text(584, 60, "higher(80)", "x").text(472, 158, "floor(80) and ceiling(80)", "x").text(472, 182, "these two may give 80 itself", "").text(136, 60, "first()", "x"); FIG["near"] = f.svg()
