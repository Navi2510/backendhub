import java.util.*;

public class OptionalStream {
    record User(String name, String mail) {
        Optional<String> getEmail() { return Optional.ofNullable(mail); }
    }

    public static void main(String[] args) {
        List<User> users = List.of(new User("Aditya", "a@x.com"),
                new User("Rohit", null), new User("Sonu", "s@x.com"));

        System.out.println(users.stream()
                .map(User::getEmail)
                .filter(Optional::isPresent)
                .map(Optional::get)
                .toList());
        System.out.println(users.stream()
                .flatMap(u -> u.getEmail().stream())
                .toList());
    }
}
