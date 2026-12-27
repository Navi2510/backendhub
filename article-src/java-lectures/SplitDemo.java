import java.util.*;

public class SplitDemo {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10));
        Spliterator<Integer> second = list.spliterator();
        Spliterator<Integer> first = second.trySplit();

        first.forEachRemaining(x -> System.out.print(x + " "));
        System.out.println("| first half");
        second.tryAdvance(x -> System.out.println(x + " only one step"));
        second.forEachRemaining(x -> System.out.print(x + " "));
        System.out.println("| the rest");
    }
}
