import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "Each role has its own area")
for k, (a, b, c) in enumerate((("PLATFORM_ADMIN", "organizations, tenant admins", "/api/platform/**"), ("TENANT_ADMIN", "routes and their rules", "/api/tenant/**"), ("GATEWAY_SERVICE", "only read the routes", "/api/gateway/**"))):
    y = 20 + k * 76
    f.box(14, y, 170, 54, a, "k").arrow(186, y + 27, 238, y + 27).box(240, y, 230, 54, b, "a").arrow(472, y + 27, 524, y + 27).box(526, y, 180, 54, c, "")
FIG["roles"] = f.svg()
f = Fig(720, 150, "Creating an organization")
for k, (t, s) in enumerate((("Platform admin", "with JWT"), ("Controller", "POST"), ("OrganizationService", "slug unique?"), ("Repository", "MySQL"))):
    f.box(10 + k * 180, 46, 160, 60, t, "k" if k == 2 else "a", s)
    if k: f.arrow(10 + (k - 1) * 180 + 161, 76, 9 + k * 180, 76)
FIG["org"] = f.svg()
