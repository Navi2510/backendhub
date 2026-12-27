import java.util.*;

public class ThreeSets {
    public static void main(String[] args) {
        List<String> names = List.of("Rohit", "Aditya", "Rohan", "Abhay");
        System.out.println("HashSet:       " + new HashSet<>(names));
        System.out.println("LinkedHashSet: " + new LinkedHashSet<>(names));
        System.out.println("TreeSet:       " + new TreeSet<>(names));
    }
}
