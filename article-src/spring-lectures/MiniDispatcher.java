import java.lang.annotation.*;
import java.lang.reflect.*;
import java.util.*;

public class MiniDispatcher {
    @Retention(RetentionPolicy.RUNTIME) @interface GetMapping  { String value(); }
    @Retention(RetentionPolicy.RUNTIME) @interface PostMapping { String value(); }

    static class StudentController {
        @GetMapping("/students")  public String getAll() { return "all students"; }
        @PostMapping("/students") public String create() { return "student created"; }
    }

    record Handler(Object controller, Method method) { }
    static Map<String, Handler> table = new TreeMap<>();         // what HandlerMapping keeps

    static void scan(Object controller) {                        // once, at the start
        for (Method m : controller.getClass().getDeclaredMethods()) {
            if (m.isAnnotationPresent(GetMapping.class))
                table.put("GET " + m.getAnnotation(GetMapping.class).value(), new Handler(controller, m));
            if (m.isAnnotationPresent(PostMapping.class))
                table.put("POST " + m.getAnnotation(PostMapping.class).value(), new Handler(controller, m));
        }
    }

    static String dispatch(String request) throws Exception {    // for each request
        Handler h = table.get(request);
        return h == null ? "404" : "200 " + h.method().invoke(h.controller());
    }

    public static void main(String[] args) throws Exception {
        scan(new StudentController());
        table.forEach((k, h) -> System.out.println(k + " -> " + h.method().getName() + "()"));
        for (String r : List.of("POST /students", "GET /students", "GET /teachers"))
            System.out.println(r + ": " + dispatch(r));
    }
}
