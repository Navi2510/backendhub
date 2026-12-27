import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 230, "Three annotations in one")
f.box(20, 85, 220, 60, "@SpringBootApplication", "k")
for k, (t, s) in enumerate((("@SpringBootConfiguration", "this class may hold @Bean methods"), ("@ComponentScan", "finds your classes"), ("@EnableAutoConfiguration", "adds ready-made beans"))): f.arrow(242, 100 + k * 15, 358, 45 + k * 70).box(360, 15 + k * 70, 340, 58, t, "a", s)
FIG["three"] = f.svg()
f = Fig(720, 210, "How auto configuration decides")
f.box(20, 60, 180, 62, "library there?", "a", "@ConditionalOnClass").arrow(202, 91, 278, 91, "yes", 0, -10).box(280, 60, 200, 62, "own bean missing?", "a", "@ConditionalOnMissingBean").arrow(482, 91, 558, 91, "yes", 0, -10).box(560, 60, 145, 62, "create the\nstandard bean", "k")
f.arrow(110, 124, 110, 160, "no", 18, 4).text(110, 182, "nothing happens", "x").arrow(380, 124, 380, 160, "no", 18, 4).text(380, 182, "yours is used", "x"); FIG["auto"] = f.svg()
