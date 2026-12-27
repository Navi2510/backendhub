import java.util.concurrent.*;

public class PipelineDemo {
    public static void main(String[] args) {
        CompletableFuture<Void> pipeline = CompletableFuture
                .supplyAsync(() -> 10)
                .thenApply(x -> x * 2)
                .thenApply(x -> "Result: " + x)
                .thenAccept(System.out::println)
                .thenRun(() -> System.out.println("done"));
        pipeline.join();

        CompletableFuture<Integer> f1 = CompletableFuture.supplyAsync(() -> 10);
        CompletableFuture<Integer> f2 = CompletableFuture.supplyAsync(() -> 20);
        System.out.println(f1.thenCombine(f2, (a, b) -> a + b).join());

        int safe = CompletableFuture.supplyAsync(() -> 10 / 0)
                .exceptionally(e -> -1)
                .join();
        System.out.println(safe);
    }
}
