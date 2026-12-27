import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 210, "Who does what in Spring JDBC")
f.box(14, 70, 150, 66, "Repository", "a", "SQL, values").arrow(166, 103, 218, 103).box(220, 70, 150, 66, "JdbcTemplate", "k", "everything else").arrow(372, 103, 424, 103).box(426, 70, 150, 66, "DataSource", "a", "Hikari pool").arrow(578, 103, 630, 103).box(632, 70, 78, 66, "MySQL", ""); FIG["parts"] = f.svg()
f = Fig(720, 230, "A connection pool")
f.box(260, 24, 200, 184, "", "").text(360, 48, "pool", "x")
for k in range(3): f.box(290, 62 + k * 46, 140, 36, f"connection {k + 1}", "k" if k < 2 else "a")
for k in range(2): f.box(20, 58 + k * 60, 130, 44, f"request {k + 1}", "").arrow(152, 80 + k * 60, 288, 80 + k * 46)
f.box(570, 90, 130, 60, "MySQL", "a").arrow(462, 120, 568, 120, "stay open", 0, -8); FIG["pool"] = f.svg()
