import java.util.*;

public class PeekDemo {
    public static void main(String[] args) {
        List.of(11, 34, 1, 13).stream()
                .filter(x -> x > 10)
                .map(x -> x * 2)
                .peek(x -> System.out.println("before sorting " + x))
                .sorted()
                .forEach(System.out::println);
    }
}
