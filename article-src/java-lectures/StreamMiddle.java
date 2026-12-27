import java.util.*;
import java.util.stream.*;

public class StreamMiddle {
    public static void main(String[] args) {
        List<Integer> list = List.of(11, 34, 1, 13, 4, 34, 13);
        System.out.println(list.stream().filter(x -> x > 10).filter(x -> x % 2 == 0).toList());
        System.out.println(list.stream().filter(x -> x > 10).map(x -> x * 2).toList());
        System.out.println(list.stream().sorted().toList());
        System.out.println(list.stream().distinct().sorted((a, b) -> b - a).toList());
        System.out.println(Stream.iterate(1, x -> x + 1).limit(10).skip(5).toList());
    }
}
