import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "From the file to the object")
f.box(20, 60, 230, 76, "application.properties", "a", "payment.retry-count=5").arrow(252, 98, 298, 98).box(300, 60, 190, 76, "PaymentProperties", "k", "retryCount = 5").arrow(492, 98, 538, 98).box(540, 60, 165, 76, "PaymentGateway", "a", "getRetryCount()").text(135, 166, "values", "x").text(395, 166, "the bridge", "x").text(622, 166, "the work", "x"); FIG["props"] = f.svg()
f = Fig(720, 120, "When does the runner run?")
for k, (t, c) in enumerate((("main\nstarts", "a"), ("settings\nare read", "a"), ("beans are\nready", "a"), ("runner:\nrun(...)", "k"), ("ends or\nkeeps running", "a"))):
    f.box(12 + k * 142, 30, 118, 60, t, c)
    if k: f.arrow(12 + k * 142 - 23, 60, 12 + k * 142 - 3, 60)
FIG["run"] = f.svg()
