import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "The company comes from the login")
f.box(14, 60, 150, 70, "foodfast-admin", "", "sends a route").arrow(166, 95, 228, 95, "JWT", 0, -10).box(230, 60, 180, 70, "SecurityContext", "k", "who is it?").arrow(412, 95, 474, 95).box(476, 60, 230, 70, "Route of FoodFast", "a", "organization_id = 1"); FIG["own"] = f.svg()
f = Fig(720, 150, "What a route translates")
f.box(14, 46, 200, 60, "/foodfast/orders/7", "", "from outside").arrow(216, 76, 268, 76).box(270, 46, 180, 60, "Route", "k", "/foodfast/orders/**").arrow(452, 76, 504, 76).box(506, 46, 200, 60, "localhost:8093/orders/7", "a", "target"); FIG["route"] = f.svg()
