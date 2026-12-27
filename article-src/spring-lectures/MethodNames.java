import java.util.*;

public class MethodNames {
    enum HttpMethod { GET, POST, PUT, PATCH, DELETE }

    static Set<HttpMethod> clean(List<String> input) {
        Set<HttpMethod> result = EnumSet.noneOf(HttpMethod.class);
        for (String s : input) {
            try { result.add(HttpMethod.valueOf(s.trim().toUpperCase(Locale.ROOT))); }
            catch (IllegalArgumentException e) { throw new IllegalArgumentException("unknown method: " + s); }
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(clean(List.of("get", "post", "GET", "POST")));
        try { clean(List.of("GET", "SEARCH")); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
    }
}
