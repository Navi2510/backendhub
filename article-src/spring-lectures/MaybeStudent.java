import java.util.*;

public class MaybeStudent {
    static Map<Long, String> table = Map.of(1L, "Aditya", 2L, "Rohit");

    static Optional<String> findById(long id) {
        return Optional.ofNullable(table.get(id));
    }

    public static void main(String[] args) {
        for (long id : new long[]{2, 3}) {
            Optional<String> found = findById(id);
            System.out.println(id + " -> " + (found.isPresent() ? "200 " + found.get() : "404"));
        }
        System.out.println(findById(3).orElse("nobody"));
    }
}
