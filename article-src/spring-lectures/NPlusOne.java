import java.util.*;

public class NPlusOne {
    static int queries;
    static Map<Integer, String> cache = new HashMap<>();          // the persistence context

    record Student(int id, int departmentId) {
        String departmentName() {                                 // LAZY: only now
            return cache.computeIfAbsent(departmentId, d -> { queries++; return "department " + d; });
        }
    }

    static List<Student> findAll(int students, int departments) {
        queries++;                                                // SELECT * FROM student
        List<Student> list = new ArrayList<>();
        for (int i = 0; i < students; i++) list.add(new Student(i, i % departments));
        return list;
    }

    static void run(int students, int departments) {
        queries = 0; cache.clear();
        for (Student s : findAll(students, departments)) s.departmentName();
        System.out.println(students + " students, " + departments + " departments: " + queries + " queries");
    }

    public static void main(String[] args) {
        run(100, 100);
        run(100, 3);
    }
}
