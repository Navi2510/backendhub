import java.util.*;

public class OnePlace {
    static class NotFound extends RuntimeException { NotFound(String m) { super(m); } }
    static class Duplicate extends RuntimeException { Duplicate(String m) { super(m); } }
    static Map<Integer, String> students = new HashMap<>(Map.of(1, "Aditya"));

    static String get(int id) {                              // service: says what is wrong
        return Optional.ofNullable(students.get(id))
                .orElseThrow(() -> new NotFound("student " + id + " not found"));
    }
    static String create(int id, String name) {
        if (students.containsKey(id)) throw new Duplicate("student " + id + " exists");
        students.put(id, name);
        return name;
    }

    static String answer(java.util.function.Supplier<String> work) {   // the only place for errors
        try { return "200 " + work.get(); }
        catch (NotFound e)  { return "404 " + e.getMessage(); }
        catch (Duplicate e) { return "409 " + e.getMessage(); }
        catch (Exception e) { return "500 something went wrong"; }
    }

    public static void main(String[] args) {
        System.out.println(answer(() -> get(1)));
        System.out.println(answer(() -> get(100)));
        System.out.println(answer(() -> create(1, "Rohit")));
        System.out.println(answer(() -> "" + 1 / (students.size() - 1)));
    }
}
