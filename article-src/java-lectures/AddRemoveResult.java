import java.util.*;

public class AddRemoveResult {
    public static void main(String[] args) {
        Collection<Integer> list = new ArrayList<>(List.of(1, 2, 3));
        Collection<Integer> set = new HashSet<>(List.of(1, 2, 3));

        System.out.println(list.add(3) + " " + list);
        System.out.println(set.add(3) + " " + set);

        System.out.println(list.remove(3) + " " + list);     // only the first 3
        System.out.println(list.remove(4) + " " + list);
    }
}
