import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 260, "Your code knows only the interfaces")
f.box(14, 95, 130, 66, "Your code", "").arrow(146, 128, 218, 128).box(220, 95, 160, 66, "JDBC", "k", "interfaces in java.sql")
for k, (d, b) in enumerate((("MySQL driver", "MySQL"), ("PostgreSQL driver", "PostgreSQL"), ("Oracle driver", "Oracle"))):
    y = 14 + k * 82
    f.arrow(382, 128, 438, y + 30).box(440, y, 150, 60, d, "a").arrow(592, y + 30, 618, y + 30).box(620, y, 92, 60, b, "")
FIG["driver"] = f.svg()
f = Fig(720, 230, "The cursor of a ResultSet")
for k, t in enumerate(("id | name | email | age", "1 | Aditya | adi@gmail.com | 28", "2 | Rohit | rohit@gmail.com | 27", "3 | Sohan | sohan@gmail.com | 21")):
    f.box(300, 14 + k * 52, 380, 42, t, "k" if k == 0 else "a")
f.text(140, 40, "at first: before the first row", "x").text(140, 92, "after next(): true", "x").text(140, 144, "after next(): true", "x").text(140, 196, "one more after this: false", "x")
for k in range(4): f.arrow(250, 36 + k * 52, 298, 36 + k * 52)
FIG["cursor"] = f.svg()
