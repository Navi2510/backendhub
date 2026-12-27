import java.util.*;

public class ForEachDemo {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3);
        list.forEach(x -> System.out.print(x + " "));
        System.out.println();
        list.forEach(System.out::println);           // method reference
    }
}
