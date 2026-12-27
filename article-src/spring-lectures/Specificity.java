import java.util.*;

public class Specificity {
    static boolean matches(String pattern, String path) {
        if (!pattern.endsWith("/**")) return pattern.equals(path);
        String prefix = pattern.substring(0, pattern.length() - 3);
        return path.equals(prefix) || path.startsWith(prefix + "/");
    }

    public static void main(String[] args) {
        List<String> routes = new ArrayList<>(List.of("/foodfast/**", "/quickshop/orders/**",
                "/foodfast/orders/**", "/foodfast/login"));
        // the most exact first: without ** before with **, then the longer one
        routes.sort(Comparator.comparing((String r) -> r.endsWith("/**")).thenComparing(r -> -r.length()));
        System.out.println(routes);

        for (String path : List.of("/foodfast/orders/7", "/foodfast/login", "/foodfast/menu", "/other"))
            System.out.println(path + " -> " + routes.stream().filter(r -> matches(r, path)).findFirst().orElse("404"));
    }
}
