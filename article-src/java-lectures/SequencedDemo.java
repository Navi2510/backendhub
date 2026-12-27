import java.util.*;

public class SequencedDemo {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(2, 3, 4));
        list.addFirst(1);
        list.addLast(5);
        System.out.println(list);
        System.out.println(list.getFirst() + " " + list.getLast());
        list.removeFirst();
        list.removeLast();
        System.out.println(list);
    }
}
