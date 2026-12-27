import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 330, "When the proxy is made")
for k, (t, c) in enumerate((("1  create the object", ""), ("2  inject dependencies", ""), ("3  @PostConstruct", ""), ("4  BeanPostProcessor: does an aspect fit?", "k"))):
    f.box(180, 12 + k * 58, 360, 44, t, c)
    if k: f.arrow(360, 56 + (k - 1) * 58, 360, 68 + (k - 1) * 58)
f.arrow(280, 232, 180, 268, "no", -12, 0).arrow(440, 232, 540, 268, "yes", 14, 0).box(60, 270, 230, 48, "the bean itself", "a").box(430, 270, 230, 48, "a proxy", "a"); FIG["when"] = f.svg()
