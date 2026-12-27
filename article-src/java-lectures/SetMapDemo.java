import java.util.*;

public class SetMapDemo {
    public static void main(String[] args) {
        Set<Integer> set = new HashSet<>();
        for (int x : new int[]{2, 3, 5, 2, 5}) set.add(x);
        System.out.println(set.size() + " " + set.contains(5));

        Map<String, Integer> rolls = new HashMap<>();
        rolls.put("Aditya", 101);
        rolls.put("Rohit", 102);
        System.out.println(rolls.get("Aditya"));

        rolls.put("Aditya", 105);            // same key again
        System.out.println(rolls.get("Aditya") + " " + rolls.size());
    }
}
