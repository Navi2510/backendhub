import java.util.*;
import java.util.concurrent.atomic.AtomicReference;

public class RouteRegistry {
    record GatewayRoute(String prefix, String target) { }

    private final AtomicReference<List<GatewayRoute>> routes = new AtomicReference<>(List.of());

    void reload(List<GatewayRoute> fresh) { routes.set(List.copyOf(fresh)); }      // exchanged all at once

    String find(String path) {
        for (GatewayRoute r : routes.get())
            if (path.equals(r.prefix()) || path.startsWith(r.prefix() + "/"))
                return r.target() + path.substring(r.prefix().length());
        return "404";
    }

    public static void main(String[] args) {
        RouteRegistry registry = new RouteRegistry();
        System.out.println(registry.find("/foodfast/orders/7"));

        registry.reload(List.of(new GatewayRoute("/foodfast/orders", "http://localhost:8093/orders")));
        System.out.println(registry.find("/foodfast/orders/7"));

        registry.reload(List.of(new GatewayRoute("/foodfast/orders", "http://localhost:9000/orders")));   // after an event
        System.out.println(registry.find("/foodfast/orders/7"));
    }
}
