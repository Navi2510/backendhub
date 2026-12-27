import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 280, "Two threads book the same seat with compareAndSet")
f.box(270, 14, 180, 46, "seat = EMPTY", "")
f.box(30, 100, 260, 54, "T1: EMPTY? then Aditya", "a", "compareAndSet").box(430, 100, 260, 54, "T2: EMPTY? then Rohit", "a", "compareAndSet")
f.arrow(320, 60, 190, 98).arrow(400, 60, 540, 98)
f.box(60, 200, 200, 54, "true", "k", "seat = Aditya").box(460, 200, 200, 54, "false", "o", "it is not EMPTY any more")
f.arrow(160, 154, 160, 198).arrow(560, 154, 560, 198); FIG["seat"] = f.svg()
