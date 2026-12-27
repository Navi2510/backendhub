import java.util.*;

public class MiniContext {
    static class Student {
        long id; String name;
        Student(long id, String name) { this.id = id; this.name = name; }
    }
    static Map<Long, String> database = new HashMap<>(Map.of(1L, "Rahul"));

    static class PersistenceContext {
        private final Map<Long, Student> managed = new HashMap<>();
        private final Map<Long, String> snapshot = new HashMap<>();        // how it was when loaded

        Student find(long id) {
            if (managed.containsKey(id)) return managed.get(id);           // no question to the database
            System.out.println("  SELECT ... WHERE id = " + id);
            Student s = new Student(id, database.get(id));
            managed.put(id, s);
            snapshot.put(id, s.name);
            return s;
        }
        void detach(Student s) { managed.remove(s.id); }

        void flush() {
            for (Student s : managed.values())
                if (!s.name.equals(snapshot.get(s.id))) {                  // dirty checking
                    System.out.println("  UPDATE ... SET name = " + s.name + " WHERE id = " + s.id);
                    database.put(s.id, s.name);
                    snapshot.put(s.id, s.name);
                }
        }
    }

    public static void main(String[] args) {
        PersistenceContext context = new PersistenceContext();
        Student a = context.find(1), b = context.find(1);
        System.out.println("same object: " + (a == b));
        a.name = "Rohan";
        a.name = "Mohit";
        System.out.println("in the database: " + database.get(1L));
        context.flush();
        System.out.println("in the database: " + database.get(1L));

        context.detach(a);
        a.name = "Arun";
        context.flush();
        System.out.println("in the database: " + database.get(1L));
    }
}
