import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 190, "The client asks, the server answers")
f.box(20, 60, 170, 70, "Client", "a", "asks").box(530, 60, 170, 70, "Server", "k", "answers")
f.arrow(192, 80, 528, 80, "HTTP request: GET /courses", 0, -10).arrow(528, 112, 192, 112, "HTTP response: 200 OK + data", 0, 22)
f.text(20, 160, "browser, app, Postman, another server", "x", "start").text(615, 160, "the computer with the application", "x"); FIG["cs"] = f.svg()
f = Fig(720, 230, "A normal program ends, a website keeps running")
for k, t in enumerate(("start", "run", "stop", "exit")):
    f.box(20 + k * 82, 60, 68, 40, t, "a")
    if k: f.arrow(6 + k * 82, 80, 18 + k * 82, 80)
f.text(170, 38, "a normal Java program", "x").text(540, 38, "a website", "x")
f.box(390, 60, 70, 40, "start", "a").arrow(462, 80, 488, 80).box(490, 60, 200, 40, "wait for a request", "k").arrow(590, 102, 590, 138).box(490, 140, 200, 40, "answer it", "k").text(410, 165, "again and again", "x")
f.arrow(488, 150, 488, 102); FIG["flow"] = f.svg()
f = Fig(720, 250, "Tomcat stands between the browser and your code")
f.box(16, 90, 120, 60, "Browser", "a").box(230, 30, 260, 190, "").text(360, 54, "Tomcat (servlet container)", "x")
for k, t in enumerate(("opens the port", "reads the bytes", "manages threads", "builds the response")): f.box(250, 68 + k * 36, 220, 30, t, "")
f.box(580, 60, 124, 46, "HelloServlet", "k").box(580, 140, 124, 46, "OrderServlet", "k")
f.arrow(138, 108, 228, 108, "request", 0, -8).arrow(228, 134, 138, 134, "response", 0, 20).arrow(492, 83, 578, 83, "calls", 0, -8).arrow(492, 163, 578, 163); FIG["tomcat"] = f.svg()
f = Fig(720, 270, "The Spring family")
f.box(110, 14, 500, 50, "Spring Boot", "k", "sets everything up for you")
for k, t in enumerate(("Spring MVC", "Spring Data", "Spring AOP", "Spring Security", "Spring AI")): f.box(14 + k * 140, 104, 130, 50, t, "a").arrow(79 + k * 140, 66, 79 + k * 140, 102).arrow(79 + k * 140, 192, 79 + k * 140, 156)
f.box(14, 194, 690, 56, "Spring Core", "k", "IoC, dependency injection, beans"); FIG["family"] = f.svg()
f = Fig(720, 110, "From Java objects to the database")
for k, (t, x) in enumerate((("Spring Data JPA", "least code"), ("Hibernate", "does what JPA says"), ("JDBC", "sends the SQL"), ("Database", ""))):
    f.box(10 + k * 180, 28, 160, 56, t, "a" if k < 3 else "k", x)
    if k: f.arrow(172 + (k - 1) * 180, 56, 188 + (k - 1) * 180, 56)
FIG["data"] = f.svg()
