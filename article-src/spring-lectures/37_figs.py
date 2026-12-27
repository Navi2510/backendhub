import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 280, "From Tomcat to the right chain")
f.box(14, 100, 90, 56, "Tomcat", "").arrow(106, 128, 134, 128).box(136, 100, 170, 56, "DelegatingFilterProxy", "a").arrow(308, 128, 336, 128).box(338, 100, 140, 56, "FilterChainProxy", "k")
for k, (t, s) in enumerate((("SecurityFilterChain", "/api/**"), ("SecurityFilterChain", "/admin/**"), ("SecurityFilterChain", "everything else"))):
    f.box(540, 20 + k * 86, 166, 62, t, "a", s).arrow(480, 116 + k * 12, 538, 51 + k * 86)
FIG["chains"] = f.svg()
f = Fig(720, 330, "The way of a login")
f.box(14, 30, 150, 60, "Filter", "", "reads name and password").arrow(166, 60, 218, 60).box(220, 30, 200, 60, "AuthenticationManager", "k", "who can check this?").arrow(422, 60, 474, 60).box(476, 30, 230, 60, "DaoAuthenticationProvider", "k", "does the checking")
f.arrow(540, 92, 470, 148, "1", -14, 0).arrow(640, 92, 640, 148, "2", 14, 0).box(330, 150, 190, 60, "UserDetailsService", "a", "finds the user").box(550, 150, 156, 60, "PasswordEncoder", "a", "matches").arrow(328, 180, 266, 180).box(110, 150, 154, 60, "Repository", "", "database")
f.box(220, 256, 300, 56, "SecurityContext", "a", "Authentication, authenticated: true").arrow(630, 212, 522, 268, "fits", 22, 10); FIG["login"] = f.svg()
