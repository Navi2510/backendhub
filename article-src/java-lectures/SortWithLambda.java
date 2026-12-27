import java.util.*;

public class SortWithLambda {
    record Student(String name, int rollNo, int marks) { }

    public static void main(String[] args) {
        List<Student> list = new ArrayList<>(List.of(new Student("Rohit", 102, 89),
                new Student("Aditya", 101, 85), new Student("Rohan", 103, 93)));

        Collections.sort(list, (a, b) -> a.name().compareTo(b.name()));
        System.out.println(list.get(0));
        Collections.sort(list, (a, b) -> b.marks() - a.marks());
        System.out.println(list.get(0));
    }
}
