import java.util.*;

public class RemoveSafely {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5));
        Iterator<Integer> it = list.iterator();
        while (it.hasNext()) {
            if (it.next() == 3) it.remove();         // through the iterator
        }
        System.out.println(list);
    }
}
