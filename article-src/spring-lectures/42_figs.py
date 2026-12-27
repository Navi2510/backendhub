import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Two companies, one gateway")
f.box(14, 40, 180, 50, "/foodfast/orders", "").box(14, 140, 180, 50, "/quickshop/orders", "").box(280, 80, 150, 70, "GateKeeper", "k").arrow(196, 65, 278, 102).arrow(196, 165, 278, 128)
f.box(530, 40, 176, 50, "FoodFast orders", "a", ":8093").box(530, 140, 176, 50, "QuickShop orders", "a", ":8103").arrow(432, 102, 528, 65).arrow(432, 128, 528, 165); FIG["tenants"] = f.svg()
f = Fig(720, 330, "The tables")
f.box(270, 14, 180, 50, "organizations", "k").box(14, 14, 180, 50, "management_users", "a").box(14, 110, 180, 50, "roles", "a").arrow(268, 39, 196, 39, "0..1", 0, -9).arrow(104, 66, 104, 108)
f.box(270, 130, 180, 50, "api_routes", "k").arrow(360, 66, 360, 128, "many", 28, 4).box(150, 260, 210, 50, "route_allowed_methods", "a").box(390, 260, 180, 50, "route_header_rules", "a").arrow(320, 182, 270, 258).arrow(400, 182, 460, 258)
f.box(500, 14, 206, 50, "audit_records", "o").arrow(452, 39, 498, 39).box(500, 130, 206, 50, "route versions", "o").arrow(440, 66, 530, 128); FIG["tables"] = f.svg()
