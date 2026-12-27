import java.util.*;

public class OptionalRead {
    static String costly() {
        System.out.println("costly() is running");
        return "Unknown";
    }

    public static void main(String[] args) {
        Optional<String> name = Optional.of("Aditya");
        Optional<String> none = Optional.empty();

        name.ifPresent(System.out::println);
        none.ifPresent(System.out::println);
        System.out.println(none.orElse("Unknown"));
        none.ifPresentOrElse(System.out::println, () -> System.out.println("nobody"));

        System.out.println(name.orElse(costly()));
        System.out.println(name.orElseGet(() -> costly()));

        none.orElseThrow();
    }
}
