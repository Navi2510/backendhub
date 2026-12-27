import java.util.*;

public class OptionalFlat {
    record Address(String city) { }
    record User(Optional<Address> address) { }

    public static void main(String[] args) {
        Optional<User> user = Optional.of(new User(Optional.of(new Address("Delhi"))));
        Optional<Optional<Address>> boxInBox = user.map(User::address);
        System.out.println(boxInBox);
        System.out.println(user.flatMap(User::address).map(Address::city).get());

        Optional<String> name = Optional.of("Aditya");
        System.out.println(name.filter(s -> s.length() > 10).orElse("empty"));
        System.out.println(name.filter(s -> s.length() > 5).orElse("empty"));
        name.map(String::length).filter(n -> n > 4).ifPresent(System.out::println);
    }
}
