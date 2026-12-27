import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "DTO outside, entity inside")
f.box(14, 60, 110, 66, "Client", "").box(200, 60, 140, 66, "Controller", "a").box(416, 60, 130, 66, "Service", "k", "translates").box(620, 60, 90, 66, "DB", "a")
f.arrow(126, 80, 198, 80).arrow(198, 108, 126, 108).arrow(342, 80, 414, 80).arrow(414, 108, 342, 108).arrow(548, 80, 618, 80).arrow(618, 108, 548, 108)
f.text(270, 32, "request DTO, response DTO", "x").text(585, 32, "entity", "x").text(270, 160, "outside world", "x").text(585, 160, "inside world", "x"); FIG["worlds"] = f.svg()
f = Fig(720, 190, "Where the check happens")
f.box(14, 60, 120, 60, "JSON", "").arrow(136, 90, 178, 90).box(180, 60, 150, 60, "Request DTO", "a").arrow(332, 90, 374, 90).box(376, 60, 120, 60, "@Valid", "k", "check").arrow(498, 75, 568, 45, "ok", 0, -8).arrow(498, 105, 568, 140, "not ok", -26, 22).box(570, 16, 136, 56, "Service", "a").box(570, 116, 136, 56, "400", "o", "Bad Request"); FIG["valid"] = f.svg()
