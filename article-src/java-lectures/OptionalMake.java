import java.util.*;

public class OptionalMake {
    static Optional<String> getName(boolean found) {
        return found ? Optional.of("Aditya") : Optional.empty();
    }

    public static void main(String[] args) {
        System.out.println(getName(true));
        System.out.println(getName(false));
        System.out.println(Optional.ofNullable(null));
        System.out.println(Optional.of((String) null));
    }
}
