import java.util.*;

public class FlatMapDemo {
    public static void main(String[] args) {
        List<List<Integer>> lists = List.of(List.of(1, 2), List.of(3, 4));

        lists.stream().map(l -> l.size()).forEach(System.out::println);
        System.out.println(lists.stream()
                .flatMap(l -> l.stream())
                .map(x -> x * 2)
                .toList());
    }
}
