import java.util.*;
import java.util.stream.*;

public class GroupingDemo {
    public static void main(String[] args) {
        List<String> words = List.of("AA", "DD", "BBB", "CCCC");
        Map<Integer, List<String>> byLength = words.stream()
                .collect(Collectors.groupingBy(String::length));
        System.out.println(byLength);

        System.out.println(words.stream().collect(Collectors.groupingBy(String::length,
                Collectors.mapping(String::toLowerCase, Collectors.toList()))));

        System.out.println(List.of(1, 13, 14, 9).stream()
                .collect(Collectors.partitioningBy(x -> x % 2 == 0)));
    }
}
