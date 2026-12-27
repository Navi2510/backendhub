import java.util.*;

public class ReduceDemo {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 13, 11, 9);
        System.out.println(list.stream().reduce((a, b) -> a + b).get());
        System.out.println(list.stream().reduce(0, (a, b) -> a + b));
        System.out.println(list.stream().reduce(1, (a, b) -> a * b));

        System.out.println(list.stream().filter(x -> x > 10).count());
        System.out.println(list.stream().mapToInt(x -> x).sum());
        System.out.println(list.stream().mapToInt(x -> x).max().getAsInt());
        System.out.println(list.stream().mapToInt(x -> x).average().getAsDouble());
    }
}
