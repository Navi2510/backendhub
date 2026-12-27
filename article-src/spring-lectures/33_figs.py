import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "A transaction has only two endings")
f.box(14, 80, 100, 62, "BEGIN", "").arrow(116, 111, 158, 111).box(160, 80, 130, 62, "A - 10000", "a").arrow(292, 111, 334, 111).box(336, 80, 130, 62, "B + 10000", "a").arrow(468, 100, 538, 52, "all went well", -4, -14).arrow(468, 122, 538, 180, "exception", -14, 18).box(540, 20, 166, 60, "COMMIT", "k", "both are stored").box(540, 150, 166, 60, "ROLLBACK", "o", "as if nothing happened"); FIG["ends"] = f.svg()
