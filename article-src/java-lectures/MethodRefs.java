import java.util.*;
import java.util.function.*;

public class MethodRefs {
    public static void main(String[] args) {
        Function<Integer, Integer> abs = Math::abs;           // x -> Math.abs(x)
        Consumer<String> print = System.out::println;         // x -> System.out.println(x)
        Predicate<String> empty = String::isEmpty;            // s -> s.isEmpty()
        Supplier<List<Integer>> newList = ArrayList::new;     // () -> new ArrayList<>()

        System.out.println(abs.apply(-7));
        print.accept("Hello");
        System.out.println(empty.test("") + " " + empty.test("Hi"));
        List<Integer> l = newList.get();
        l.add(1);
        System.out.println(l);
    }
}
