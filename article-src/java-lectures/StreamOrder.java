import java.util.*;

public class StreamOrder {
    public static void main(String[] args) {
        List<Integer> list = List.of(5, 12, 7, 20);
        Optional<Integer> first = list.stream()
                .filter(x -> { System.out.println("filter " + x); return x > 10; })
                .map(x -> { System.out.println("map " + x); return x * 2; })
                .findFirst();
        System.out.println(first.get());

        list.stream().filter(x -> { System.out.println("never seen"); return true; });
    }
}
