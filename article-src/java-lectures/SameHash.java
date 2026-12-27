import java.util.*;

public class SameHash {
    public static void main(String[] args) {
        System.out.println("Aa".hashCode() + " " + "BB".hashCode());
        System.out.println("Aa".equals("BB"));

        Set<String> s = new HashSet<>();
        System.out.println(s.add("Aa") + " " + s.add("BB") + " " + s.add("Aa"));
        System.out.println(s.size());
    }
}
