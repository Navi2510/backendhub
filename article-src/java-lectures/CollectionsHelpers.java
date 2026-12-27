import java.util.*;

public class CollectionsHelpers {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(30, 10, 50, 10, 20));
        System.out.println(Collections.max(list) + " " + Collections.min(list) + " " + Collections.frequency(list, 10));

        Collections.sort(list);
        System.out.println(list + " 30 is at " + Collections.binarySearch(list, 30));
        Collections.reverse(list);
        System.out.println(list);
        Collections.swap(list, 0, 4);
        System.out.println(list);
        Collections.fill(list, 0);
        System.out.println(list);

        List<Integer> view = Collections.unmodifiableList(list);
        view.add(5);
    }
}
