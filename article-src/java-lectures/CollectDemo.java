import java.util.*;
import java.util.stream.*;

public class CollectDemo {
    public static void main(String[] args) {
        List<String> words = List.of("AA", "DD", "BBB", "CCCC");
        System.out.println(words.stream().collect(Collectors.toList()));
        System.out.println(words.stream().collect(Collectors.toSet()).size());
        System.out.println(words.stream().skip(1).collect(Collectors.toMap(s -> s.length(), s -> s)));
        System.out.println(words.stream().collect(Collectors.joining("-")));
    }
}
