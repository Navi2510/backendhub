import java.util.*;

public class StreamFirst {
    record Employee(String name, int salary) { }

    public static void main(String[] args) {
        List<Employee> employees = List.of(new Employee("Rohit", 80000),
                new Employee("Sonu", 30000), new Employee("Aditya", 60000));

        List<String> result = employees.stream()
                .filter(e -> e.salary() > 50000)
                .map(Employee::name)
                .sorted()
                .toList();
        System.out.println(result);
    }
}
