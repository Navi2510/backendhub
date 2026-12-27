import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "A wrapper in between")
f.box(14, 60, 130, 64, "Controller", "a", "writes").arrow(146, 92, 218, 92).box(220, 40, 220, 104, "wrapper", "k", "keeps the text").arrow(442, 92, 514, 92, "copy", 0, -10).box(516, 60, 190, 64, "real response", "", "to the client"); FIG["wrap"] = f.svg()
