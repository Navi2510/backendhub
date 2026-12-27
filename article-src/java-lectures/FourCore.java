import java.util.function.*;

public class FourCore {
    public static void main(String[] args) {
        Function<Integer, Integer> square = x -> x * x;
        Consumer<Integer> print = x -> System.out.println("got " + x);
        Supplier<String> greeting = () -> "Hello";
        Predicate<Integer> isEven = x -> x % 2 == 0;

        System.out.println(square.apply(5));
        print.accept(7);
        System.out.println(greeting.get());
        System.out.println(isEven.test(8) + " " + isEven.test(7));
    }
}
