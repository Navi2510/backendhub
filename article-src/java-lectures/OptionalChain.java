import java.util.*;

public class OptionalChain {
    record Address(String city) { }
    record User(Address address) { }

    static void printCity(User u) {
        Optional.ofNullable(u)
                .map(User::address)
                .map(Address::city)
                .ifPresentOrElse(System.out::println, () -> System.out.println("no city"));
    }

    public static void main(String[] args) {
        printCity(new User(new Address("Delhi")));
        printCity(new User(new Address(null)));
        printCity(new User(null));
        printCity(null);
    }
}
