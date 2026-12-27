import java.util.*;

public class FilterChainDemo {
    interface Filter { void doFilter(String token, List<Filter> chain); }

    static void next(String token, List<Filter> chain) {          // what chain.doFilter does
        if (chain.isEmpty()) System.out.println("      controller works");
        else chain.get(0).doFilter(token, chain.subList(1, chain.size()));
    }

    public static void main(String[] args) {
        Filter auth = (token, chain) -> {
            System.out.println("auth: in");
            if (!token.equals("12345")) { System.out.println("auth: 401, stop"); return; }
            next(token, chain);
            System.out.println("auth: out");
        };
        Filter log = (token, chain) -> {
            System.out.println("   log: in");
            next(token, chain);
            System.out.println("   log: out");
        };
        next("12345", List.of(auth, log));
        System.out.println("---");
        next("999", List.of(auth, log));
    }
}
