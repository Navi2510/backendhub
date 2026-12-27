import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 180, "Your user and the one Spring wants")
f.box(14, 50, 190, 80, "User", "a", "your entity, your table").arrow(206, 90, 268, 90).box(270, 50, 180, 80, "Adapter", "k", "you write it").arrow(452, 90, 514, 90).box(516, 50, 190, 80, "UserDetails", "a", "interface of Spring"); FIG["adapter"] = f.svg()
f = Fig(720, 220, "Three tables")
f.text(110, 26, "users", "x").text(360, 26, "user_roles", "x").text(610, 26, "roles", "x")
for k, t in enumerate(("1 | aditya", "2 | rohit")): f.box(30, 56 + k * 80, 160, 48, t, "a")
for k, t in enumerate(("1 | 1", "1 | 2", "2 | 1")): f.box(290, 40 + k * 58, 140, 44, t, "k")
for k, t in enumerate(("1 | ROLE_USER", "2 | ROLE_ADMIN")): f.box(530, 56 + k * 80, 160, 48, t, "a")
f.arrow(288, 62, 192, 76).arrow(288, 120, 192, 86).arrow(288, 178, 192, 162).arrow(432, 62, 528, 76).arrow(432, 120, 528, 156).arrow(432, 178, 528, 90); FIG["roles"] = f.svg()
f = Fig(720, 220, "Registering and logging in")
f.text(70, 24, "register", "x").box(14, 36, 150, 54, "secret123", "").arrow(166, 63, 248, 63).box(250, 36, 200, 54, "encode", "k", "new salt").arrow(452, 63, 534, 63).box(536, 36, 170, 54, "$2a$10$...", "a", "in the table")
f.text(56, 132, "log in", "x").box(14, 146, 150, 54, "secret123", "").arrow(166, 173, 248, 173).box(250, 146, 200, 54, "matches", "k", "salt from the table").arrow(536, 92, 452, 150).arrow(452, 180, 534, 180).box(536, 152, 170, 48, "true or false", "o"); FIG["bcrypt"] = f.svg()
