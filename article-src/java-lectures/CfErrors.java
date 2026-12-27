import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;

public class CfErrors {
    static CompletableFuture<Integer> divide(int b) {
        return CompletableFuture.supplyAsync(() -> 10 / b);
    }

    public static void main(String[] args) {
        System.out.println(divide(0).exceptionally(e -> -1).join());

        System.out.println(divide(0).handle((r, e) -> e != null ? "fallback" : "result " + r).join());
        System.out.println(divide(5).handle((r, e) -> e != null ? "fallback" : "result " + r).join());

        CompletableFuture<Integer> logged = divide(5).whenComplete((r, e) ->
                System.out.println("log: " + r + ", error: " + e));
        System.out.println(logged.join());

        try { divide(0).join(); }
        catch (CompletionException e) { System.out.println("cause: " + e.getCause().getMessage()); }
    }
}
