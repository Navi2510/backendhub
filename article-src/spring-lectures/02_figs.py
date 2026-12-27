import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "The IP address finds the computer, the port finds the program")
f.box(14, 88, 160, 54, "message", "a", "to 192.168.1.10:8080").arrow(176, 115, 268, 115)
f.box(270, 20, 436, 192, "").text(488, 44, "your computer, 192.168.1.10", "x")
for k, (t, x) in enumerate((("Chrome", "port 5000"), ("WhatsApp", "port 5222"), ("Zoom", "port 8801"), ("Spring Boot app", "port 8080"))): f.box(290 + (k % 2) * 204, 62 + (k // 2) * 70, 190, 56, t, "k" if k == 3 else "", x)
FIG["port"] = f.svg()
f = Fig(720, 210, "From the name to the application")
f.box(14, 110, 120, 56, "Browser", "a").box(210, 14, 120, 50, "DNS", "", "the phone book").arrow(100, 108, 208, 52, "1. IP address?", -58, -4).arrow(258, 66, 136, 128)
f.box(320, 100, 380, 90, "").box(340, 118, 150, 56, "Reverse proxy", "k", "port 443").box(530, 118, 150, 56, "Spring Boot", "k", "port 8080").arrow(136, 146, 338, 146, "2. https request", -8, 20).arrow(492, 146, 528, 146).text(510, 92, "server", "x"); FIG["dns"] = f.svg()
f = Fig(720, 130, "What happens with /hello")
for k, (t, x) in enumerate((("Browser", "GET /hello"), ("Tomcat", "port 8080"), ("Spring MVC", "who has /hello?"), ("hello()", "your method"))):
    f.box(10 + k * 180, 36, 156, 58, t, "a" if k in (0, 3) else "k", x)
    if k: f.arrow(168 + (k - 1) * 180, 56, 188 + (k - 1) * 180, 56).arrow(188 + (k - 1) * 180, 78, 168 + (k - 1) * 180, 78)
FIG["hello"] = f.svg()
