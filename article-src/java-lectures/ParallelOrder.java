import java.util.*;

public class ParallelOrder {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11);

        list.parallelStream().map(x -> x * 2)
                .forEachOrdered(x -> System.out.print(x + " "));
        System.out.println();

        System.out.println(list.parallelStream().map(x -> x * 2).toList());
        System.out.println(list.parallelStream().mapToInt(x -> x).sum());
    }
}
