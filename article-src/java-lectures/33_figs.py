import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 240, "Each place of the array is a bucket with a linked list")
for k in range(5): f.box(130 + k * 94, 40, 88, 44, "", "").text(174 + k * 94, 30, str(k))
f.text(65, 66, "buckets", "x")
for x, y, t in ((0, 110, "Aditya"), (0, 176, "Rohan"), (1, 110, "Rohit"), (4, 110, "Abhay")):
    f.box(130 + x * 94, y, 88, 42, t, "a").arrow(174 + x * 94, y - 26 if y == 110 else y - 24, 174 + x * 94, y - 2)
f.text(400, 200, "collision in bucket 0: chaining", "x"); FIG["buckets"] = f.svg()
f = Fig(720, 160, "The way of a key into its bucket")
for k, (t, s) in enumerate((("\"Aditya\"", "the key"), ("hashCode()", "gives an int"), ("% n", "0 to n - 1"), ("bucket", "go straight there"), ("equals", "which node is it?"))):
    f.box(8 + k * 143, 45, 122, 62, t, "k" if k in (1, 4) else "a", s)
    if k: f.arrow(131 + (k - 1) * 143, 76, 149 + (k - 1) * 143, 76)
FIG["way"] = f.svg()
f = Fig(720, 200, "Java builds each set on top of a map")
for k, (a, b) in enumerate((("HashSet", "HashMap"), ("LinkedHashSet", "LinkedHashMap"), ("TreeSet", "TreeMap"))): f.box(40 + k * 225, 25, 190, 46, a, "a").box(40 + k * 225, 130, 190, 46, b, "k").arrow(135 + k * 225, 72, 135 + k * 225, 128, "uses", 22, 4)
FIG["setmap"] = f.svg()
f = Fig(720, 240, "The extra links keep the order of insertion")
for k in range(5): f.box(130 + k * 94, 20, 88, 36, "").text(174 + k * 94, 14, str(k))
f.box(130, 90, 88, 40, "Abhay", "a").box(224, 90, 88, 40, "Aditya", "k").box(224, 170, 88, 40, "Rohan", "a").box(412, 90, 88, 40, "Rohit", "a").arrow(174, 56, 174, 88).arrow(268, 56, 268, 88).arrow(456, 56, 456, 88).arrow(268, 130, 268, 168)
f.arrow(313, 110, 410, 110, "1", 0, -6).arrow(412, 128, 314, 180, "2", 6, 16).arrow(223, 180, 180, 132, "3", -12, 4); FIG["linked"] = f.svg()
f = Fig(720, 250, "A binary search tree: smaller left, bigger right")
P = {50: (330, 10), 30: (180, 95), 70: (480, 95), 20: (100, 185), 40: (250, 185), 60: (410, 185), 80: (560, 185)}
for a, b in ((50, 30), (50, 70), (30, 20), (30, 40), (70, 60), (70, 80)): f.arrow(P[a][0] + 35, P[a][1] + 46, P[b][0] + 35, P[b][1] - 2)
for v, (x, y) in P.items(): f.box(x, y, 70, 46, str(v), "k" if v == 50 else "a")
FIG["bst"] = f.svg()
f = Fig(720, 250, "The same three values, without and with balance")
f.box(60, 20, 66, 44, "50", "a").box(140, 100, 66, 44, "60", "a").box(220, 180, 66, 44, "70", "a").arrow(110, 64, 160, 98).arrow(190, 144, 240, 178).text(120, 240, "like a linked list", "x")
f.box(520, 40, 66, 44, "60", "k").box(430, 135, 66, 44, "50", "a").box(610, 135, 66, 44, "70", "a").arrow(535, 84, 475, 133).arrow(571, 84, 632, 133).arrow(330, 110, 400, 110, "balance", 0, -8); FIG["bal"] = f.svg()
