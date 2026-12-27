import java.util.function.*;

public class ComposeDemo {
    public static void main(String[] args) {
        Function<Integer, Integer> add2 = x -> x + 2;
        Function<Integer, Integer> times3 = x -> x * 3;

        System.out.println(add2.andThen(times3).apply(2));    // (2 + 2) * 3
        System.out.println(add2.compose(times3).apply(2));    // (2 * 3) + 2

        Function<String, String> trim = String::trim;
        System.out.println(trim.andThen(String::toUpperCase).andThen(String::length).apply("  hello "));
    }
}
