import java.util.*;
import java.util.function.Predicate;

public class FirstChainWins {
    record Chain(String name, Predicate<String> matches, List<String> filters) { }

    static void request(String path, List<Chain> chains) {
        for (Chain chain : chains)
            if (chain.matches().test(path)) {
                System.out.println(path + " -> " + chain.name() + " " + chain.filters());
                return;                                             // the others are not asked any more
            }
        System.out.println(path + " -> no chain, not protected!");
    }

    public static void main(String[] args) {
        Chain api = new Chain("api", p -> p.startsWith("/api/"), List.of("Bearer", "Authorization"));
        Chain admin = new Chain("admin", p -> p.startsWith("/admin/"), List.of("Login", "Authorization"));
        Chain rest = new Chain("rest", p -> true, List.of("Csrf", "Login", "Basic", "Authorization"));

        for (String path : List.of("/api/users", "/admin/stats", "/home")) request(path, List.of(api, admin, rest));
        request("/home", List.of(api, admin));
    }
}
