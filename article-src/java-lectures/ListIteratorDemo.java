import java.util.*;

public class ListIteratorDemo {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3));

        ListIterator<Integer> it = list.listIterator(3);     // stand after the last
        while (it.hasPrevious()) System.out.print(it.previous() + " ");
        System.out.println();

        it = list.listIterator();
        while (it.hasNext()) {
            int x = it.next();
            if (x == 2) it.add(25);                          // allowed here
            if (x == 3) it.remove();
        }
        System.out.println(list);
    }
}
