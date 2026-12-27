import java.util.*;

public class ListIndexMethods {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>();
        list.add(1);
        list.add(2);
        list.add(3);
        System.out.println(list.get(1));

        list.set(1, 5);                          // replace
        System.out.println("set:     " + list);
        list.add(1, 6);                          // insert, the rest moves
        System.out.println("add:     " + list);
        list.addAll(0, List.of(9, 8, 7));
        System.out.println("addAll:  " + list);
        list.remove(0);                          // by index
        System.out.println("remove:  " + list);

        list.add(5);
        System.out.println(list.indexOf(5) + " " + list.lastIndexOf(5) + " " + list.indexOf(100));
    }
}
