import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 260, "Many small tests, few big ones")
f.box(270, 14, 180, 60, "end to end", "o", "everything, slow").box(190, 92, 340, 66, "integration", "a", "several layers with database").box(90, 176, 540, 70, "unit tests", "k", "one class, thousandths of a second"); FIG["pyramid"] = f.svg()
f = Fig(720, 170, "The service is real, the repository is a double")
f.box(14, 50, 150, 70, "Test", "").arrow(166, 85, 258, 85, "calls", 0, -10).box(260, 50, 180, 70, "ProductService", "k", "the real one").arrow(442, 85, 534, 85, "findById(1)", 0, -10).box(536, 50, 170, 70, "Repository", "o", "mock: gives Laptop"); FIG["mock"] = f.svg()
