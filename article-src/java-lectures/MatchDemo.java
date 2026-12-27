import java.util.*;

public class MatchDemo {
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 13, 11, 12);
        System.out.println(list.stream().filter(x -> x > 10).findFirst().get());
        System.out.println(list.stream().anyMatch(x -> x % 2 == 0));
        System.out.println(list.stream().allMatch(x -> x % 2 == 0));
        System.out.println(list.stream().noneMatch(x -> x > 100));
    }
}
