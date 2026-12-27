import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 130, "System is a class, out is a static reference in it, println is a method of the object")
for k, (t, s) in enumerate((("System", "class"), ("out", "static reference"), ("println()", "method of PrintStream"))):
    f.box(20 + k * 240, 35, 200, 60, t, "k" if k == 0 else "a", s)
    if k < 2: f.arrow(220 + k * 240, 65, 258 + k * 240, 65, ".", 0, -4)
FIG["sout"] = f.svg()
f = Fig(720, 210, "An input stream brings data into the program and an output stream takes it out")
f.box(290, 65, 140, 80, "program", "k").box(10, 75, 130, 60, "keyboard", "", "file, network").box(580, 75, 130, 60, "screen", "", "file, network")
f.arrow(140, 105, 288, 105, "InputStream", 0, -8).arrow(430, 105, 578, 105, "OutputStream", 0, -8).text(214, 130, "System.in", "x").text(504, 130, "System.out", "x"); FIG["streams"] = f.svg()
f = Fig(720, 170, "What you type waits in a buffer and read takes one byte at a time")
for k, (c, n) in enumerate((("A", 65), ("d", 100), ("i", 105), ("t", 116), ("y", 121), ("a", 97), ("\\n", 10))): f.box(110 + k * 72, 30, 64, 56, c, "k" if k == 0 else "a", str(n))
f.arrow(142, 88, 142, 130).text(142, 150, "read() returns 65", "x"); FIG["bytes"] = f.svg()
f = Fig(720, 230, "Without a buffer every character needs a trip, with a buffer one trip brings all")
f.text(20, 25, "System.in.read()", "x", "start").box(20, 40, 150, 54, "OS buffer").box(540, 40, 150, 54, "program", "k").arrow(170, 67, 538, 67, "one character per trip", 0, -8)
f.text(20, 135, "BufferedReader", "x", "start").box(20, 150, 150, 54, "OS buffer").box(290, 150, 150, 54, "Java buffer", "a").box(540, 150, 150, 54, "program", "k").arrow(170, 177, 288, 177, "big chunk", 0, -8).arrow(440, 177, 538, 177); FIG["buffer"] = f.svg()
f = Fig(720, 120, "Bytes become characters and then lines")
for k, (t, s) in enumerate((("System.in", "bytes"), ("InputStreamReader", "characters"), ("BufferedReader", "buffer, lines"))):
    f.box(15 + k * 245, 30, 200, 60, t, "a" if k else "k", s)
    if k < 2: f.arrow(215 + k * 245, 60, 258 + k * 245, 60)
FIG["chain"] = f.svg()
