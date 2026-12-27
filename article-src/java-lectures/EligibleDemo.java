import java.util.function.*;

public class EligibleDemo {
    record Student(int marks, int age) { }

    public static void main(String[] args) {
        Predicate<Student> passed = s -> s.marks() >= 40;
        Predicate<Student> adult = s -> s.age() >= 18;

        Predicate<Student> eligible = passed.and(adult);
        System.out.println(eligible.test(new Student(50, 19)));
        System.out.println(eligible.test(new Student(50, 17)));
        System.out.println(passed.or(adult).test(new Student(50, 17)));
        System.out.println(passed.negate().test(new Student(50, 17)));

        Consumer<String> print = System.out::println;
        print.andThen(s -> System.out.println(s.toUpperCase())).accept("Aditya");
    }
}
