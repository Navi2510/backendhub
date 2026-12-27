import java.util.*;

public class ModifyInLoop {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5));
        Iterator<Integer> it = list.iterator();
        while (it.hasNext()) {
            Integer value = it.next();
            if (value == 3) list.remove(value);      // changes the list itself
            System.out.println(value);
        }
    }
}
