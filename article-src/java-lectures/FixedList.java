import java.util.*;

public class FixedList {
    public static void main(String[] args) {
        List<Integer> l = List.of(1, 2, 3);
        List<Integer> copy = List.copyOf(new ArrayList<>(l));
        System.out.println(l + " " + copy);
        l.add(4);
    }
}
