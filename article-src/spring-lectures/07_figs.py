import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 300, "The life of a bean")
S = (("container\nstarts", ""), ("configuration\nis read", ""), ("bean definitions\nare written", ""), ("object is created\n(constructor)", "a"), ("dependencies\nare injected", "a"), ("Aware methods\nare called", "a"), ("@PostConstruct", "k"), ("bean is used", "a"), ("@PreDestroy", "k"))
for k, (t, c) in enumerate(S):
    r, q = divmod(k, 3); x = 30 + q * 232; y = 16 + r * 96
    f.box(x, y, 196, 66, f"{k+1}. {t}", c)
    if q: f.arrow(x - 34, y + 33, x - 3, y + 33)
f.arrow(560, 84, 160, 110).arrow(560, 180, 160, 206); FIG["life"] = f.svg()
f = Fig(720, 210, "Singleton and prototype: who looks after the end?")
for r, (n, last, c) in enumerate((("singleton", "Spring calls\n@PreDestroy", "k"), ("prototype", "Spring lets go,\nno @PreDestroy", "o"))):
    y = 20 + r * 98
    f.text(20, y + 38, n, "x", "start")
    for k, t in enumerate(("create, inject", "@PostConstruct", "you use it")): f.box(120 + k * 148, y, 124, 62, t, "a").arrow(246 + k * 148, y + 31, 266 + k * 148, y + 31)
    f.box(568, y, 140, 62, last, c)
FIG["end"] = f.svg()
