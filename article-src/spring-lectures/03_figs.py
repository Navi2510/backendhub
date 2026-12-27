import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 200, "Library JAR and application JAR")
f.box(20, 20, 320, 160, "").text(180, 46, "library: calculator.jar", "x").box(40, 62, 280, 40, "your .class files", "a").box(40, 116, 280, 40, "pom.xml: I need mysql-connector", "")
f.box(380, 20, 320, 160, "").text(540, 46, "Spring Boot application: app.jar", "x").box(400, 62, 280, 40, "your .class files, with main", "a").box(400, 116, 280, 40, "all needed JARs inside", "k"); FIG["jars"] = f.svg()
f = Fig(720, 140, "Your super POM, your parent and your pom together are the effective POM")
for k, (t, x) in enumerate((("Super POM", "Maven's own"), ("Parent POM", "Spring Boot's"), ("Your pom.xml", "only what is special"))):
    f.box(14 + k * 176, 40, 150, 56, t, "a", x)
    if k: f.arrow(166 + (k - 1) * 176, 68, 188 + (k - 1) * 176, 68)
f.box(560, 40, 146, 56, "Effective POM", "k", "Maven uses this").arrow(518, 68, 558, 68); FIG["pom"] = f.svg()
f = Fig(720, 230, "Where Maven looks for a JAR")
f.box(14, 90, 130, 56, "pom.xml", "a", "I need X").box(240, 90, 180, 56, "Local repository", "k", ".m2/repository").box(520, 24, 186, 56, "Maven Central", "", "for everybody").box(520, 150, 186, 56, "Company repository", "", "private")
f.arrow(146, 118, 238, 118, "1. here?", 0, -8).arrow(422, 104, 518, 62, "2. not there", -10, -10).arrow(422, 134, 518, 172, "or here", -6, 20).text(330, 172, "3. saved here for next time", "x"); FIG["repo"] = f.svg()
f = Fig(720, 130, "The phases of the default lifecycle")
for k, t in enumerate(("validate", "compile", "test", "package", "verify", "install", "deploy")):
    f.box(8 + k * 102, 34, 90, 44, t, "k" if k in (3, 5) else "a")
    if k: f.arrow(99 + (k - 1) * 102, 56, 109 + (k - 1) * 102, 56)
f.text(360, 112, "mvn package runs the first four", "x"); FIG["life"] = f.svg()
