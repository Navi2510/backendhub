import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 250, "Which interface brings what")
f.box(270, 10, 180, 50, "Repository", "", "empty").box(40, 100, 260, 56, "ListCrudRepository", "a", "save, findById, delete ...").box(420, 100, 280, 56, "PagingAndSortingRepository", "a", "findAll(Sort), findAll(Pageable)").box(250, 188, 220, 54, "JpaRepository", "k", "all, plus flush").arrow(170, 98, 320, 62).arrow(560, 98, 400, 62).arrow(320, 186, 180, 158).arrow(400, 186, 550, 158); FIG["tree"] = f.svg()
f = Fig(720, 230, "What the proxy does with your call")
f.box(14, 80, 120, 62, "Service", "").arrow(136, 111, 188, 111).box(190, 80, 130, 62, "Proxy", "k").arrow(322, 100, 408, 52, "known", -10, -8).arrow(322, 122, 408, 180, "not known", -30, 16).box(410, 20, 290, 60, "SimpleJpaRepository", "a", "save, findById ... with EntityManager").box(410, 150, 290, 60, "query from the name or @Query", "a", "findByEmail ..."); FIG["proxy"] = f.svg()
