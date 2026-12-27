import java.lang.reflect.*;
import java.util.*;

public class NameToQuery {
    interface StudentRepository {
        String findByEmail(String email);
        String findByAgeGreaterThanAndName(int age, String name);
        String countByCity(String city);
    }

    static String toQuery(String method) {
        String[] parts = method.split("By", 2);                       // subject and predicate
        String select = parts[0].equals("count") ? "SELECT COUNT(s)" : "SELECT s";
        List<String> conditions = new ArrayList<>();
        for (String c : parts[1].split("And")) {
            boolean greater = c.endsWith("GreaterThan");
            String field = greater ? c.replace("GreaterThan", "") : c;
            conditions.add("s." + field.toLowerCase() + (greater ? " > ?" : " = ?"));
        }
        return select + " FROM Student s WHERE " + String.join(" AND ", conditions);
    }

    public static void main(String[] args) {
        StudentRepository repository = (StudentRepository) Proxy.newProxyInstance(
                NameToQuery.class.getClassLoader(), new Class[]{StudentRepository.class},
                (proxy, method, a) -> toQuery(method.getName()) + "  " + Arrays.toString(a));

        System.out.println(repository.findByEmail("adi@gmail.com"));   // nobody has written these methods
        System.out.println(repository.findByAgeGreaterThanAndName(18, "Adity"));
        System.out.println(repository.countByCity("Delhi"));
    }
}
