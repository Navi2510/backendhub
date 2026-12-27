import java.util.*;

public class InterceptorOrder {
    record Interceptor(String name, boolean letsThrough) {
        boolean preHandle() { System.out.println(name + ".preHandle"); return letsThrough; }
        void postHandle() { System.out.println(name + ".postHandle"); }
        void afterCompletion() { System.out.println(name + ".afterCompletion"); }
    }

    static void dispatch(List<Interceptor> chain) {                  // the DispatcherServlet
        int passed = 0;
        boolean ok = true;
        for (Interceptor i : chain) {
            if (!i.preHandle()) { ok = false; break; }
            passed++;
        }
        if (ok) {
            System.out.println("  controller");
            for (int k = passed - 1; k >= 0; k--) chain.get(k).postHandle();
        }
        for (int k = passed - 1; k >= 0; k--) chain.get(k).afterCompletion();
    }

    public static void main(String[] args) {
        dispatch(List.of(new Interceptor("A", true), new Interceptor("B", true)));
        System.out.println("---");
        dispatch(List.of(new Interceptor("A", true), new Interceptor("B", false)));
    }
}
