import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "What Spring does at the start")
S = ("start the container", "read AppConfig", "process\n@ComponentScan", "find @Component\nclasses", "write bean\ndefinitions", "create the\nobjects", "you use\nthe beans")
for k, t in enumerate(S):
    x, y = 14 + (k % 4) * 178, 16 + (k // 4) * 92
    f.box(x, y, 156, 62, f"{k+1}. {t}", "k" if k in (4, 5) else "a")
    if k % 4: f.arrow(x - 21, y + 31, x - 3, y + 31)
f.arrow(626, 80, 170, 108); FIG["steps"] = f.svg()
f = Fig(720, 220, "Two beans fit, which one shall it be?")
f.box(20, 80, 200, 60, "OrderService", "k", "needs a PaymentService").box(480, 24, 220, 60, "CardPayment", "a", "bean cardPayment").box(480, 136, 220, 60, "UpiPayment", "a", "bean upiPayment")
f.arrow(222, 98, 478, 56, "this one?", 0, -10).arrow(222, 122, 478, 164, "or this one?", 0, 22); FIG["two"] = f.svg()
f = Fig(720, 170, "Two ways to a bean")
f.box(20, 20, 280, 56, "@Component", "a", "on a class: Spring finds it").box(20, 96, 280, 56, "@Bean", "a", "on a method: Spring calls it").box(480, 56, 220, 60, "IoC container", "k", "manages all of them").arrow(302, 48, 478, 76).arrow(302, 124, 478, 96); FIG["ways"] = f.svg()
