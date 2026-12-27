import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from fig import Fig
FIG = {}
f = Fig(720, 260, "Send only when it is really stored")
f.text(200, 24, "api-management-service", "x").text(620, 24, "smart-gateway", "x")
f.box(14, 50, 170, 56, "RouteService", "k", "@Transactional").arrow(99, 108, 99, 178, "local event", 44, 4).box(14, 180, 170, 56, "EventListener", "a").arrow(186, 208, 358, 208, "AFTER_COMMIT", 0, -10).box(360, 180, 110, 56, "Kafka", "a").arrow(472, 208, 544, 208).box(546, 180, 160, 56, "Consumer", "k", "reload the routes").box(250, 50, 130, 56, "MySQL", "a").arrow(186, 78, 248, 78); FIG["commit"] = f.svg()
f = Fig(720, 170, "The gateway fetches the routes itself")
f.box(14, 50, 200, 70, "smart-gateway-service", "k", "GATEWAY_SERVICE").arrow(216, 72, 484, 72, "GET /api/gateway/routes, Bearer JWT", 0, -10).arrow(484, 104, 216, 104, "all active routes", 0, 18).box(486, 50, 220, 70, "api-management-service", "a", ":8081"); FIG["fetch"] = f.svg()
