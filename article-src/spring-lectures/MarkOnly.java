import java.util.*;

public class MarkOnly {
    static class Student {
        final long id; final String name; boolean deleted = false;
        Student(long id, String name) { this.id = id; this.name = name; }
    }
    static List<Student> table = new ArrayList<>(List.of(
            new Student(1, "Aditya"), new Student(2, "Rohit"), new Student(3, "Rahul")));

    static List<String> findByDeletedFalse() {
        return table.stream().filter(s -> !s.deleted).map(s -> s.name).toList();
    }

    public static void main(String[] args) {
        table.get(1).deleted = true;                      // soft delete: Rohit
        table.removeIf(s -> s.id == 3);                   // hard delete: Rahul

        System.out.println("rows in the table: " + table.size());
        System.out.println("the user sees: " + findByDeletedFalse());

        table.get(1).deleted = false;                     // Rohit can come back
        System.out.println("after undo: " + findByDeletedFalse());
    }
}
