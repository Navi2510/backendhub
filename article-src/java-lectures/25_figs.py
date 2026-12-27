import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 270, "Literals share one object in the pool, new makes a separate object each time")
f.frame(20, 15, 160, 240, "stack").frame(310, 15, 390, 240, "heap").box(340, 48, 330, 74, "", "o").text(400, 90, "string pool", "x")
for k, t in enumerate(("s1", "s2", "s3", "s4")): f.box(50, 50 + k * 50, 100, 40, t, "k")
f.box(500, 63, 140, 44, '"Hello"', "a").box(430, 142, 140, 40, '"Hello"', "a").box(430, 198, 140, 40, '"Hello"', "a").arrow(150, 70, 498, 78).arrow(150, 120, 498, 94).arrow(150, 170, 428, 162).arrow(150, 220, 428, 218); FIG["pool"] = f.svg()
f = Fig(720, 230, "ja and va are in the pool and the joined java is a new object outside it")
f.frame(20, 15, 160, 200, "stack").frame(310, 15, 390, 200, "heap").box(335, 45, 340, 74, "", "o").text(372, 70, "pool", "x")
f.box(50, 50, 100, 38, "b", "k").box(50, 100, 100, 38, "c", "k").box(50, 155, 100, 38, "d", "k").box(400, 62, 80, 40, '"java"', "a").box(490, 62, 80, 40, '"ja"', "a").box(580, 62, 80, 40, '"va"', "a").box(430, 150, 140, 42, '"java"', "k", "")
f.arrow(150, 69, 398, 78).arrow(150, 119, 510, 104).arrow(150, 174, 428, 171); FIG["run"] = f.svg()
f = Fig(720, 220, "Java 9 stores Latin letters in one byte each")
f.text(20, 28, "before Java 9: char[]", "x", "start").text(20, 128, "from Java 9: byte[]", "x", "start")
for k, (c, n) in enumerate((("j", 106), ("a", 97), ("v", 118), ("a", 97))): f.box(20 + k * 124, 42, 112, 50, c, "", "2 bytes").box(20 + k * 124, 142, 62, 50, str(n), "a", "1 byte")
f.text(600, 72, "8 bytes").text(600, 172, "4 bytes, coder = 0"); FIG["bytes"] = f.svg()
