import java.lang.reflect.Proxy;

public class AdviceOrder {
    interface StudentService { String createStudent(String name); }

    static class StudentServiceImpl implements StudentService {
        public String createStudent(String name) {
            if (name.isBlank()) throw new IllegalArgumentException("name is empty");
            System.out.println("    target: " + name + " saved");
            return "Student " + name;
        }
    }

    static StudentService proxyFor(StudentService target) {                 // Spring does this for you
        return (StudentService) Proxy.newProxyInstance(StudentService.class.getClassLoader(),
                new Class[]{StudentService.class}, (proxy, method, args) -> {
                    System.out.println("  @Before");
                    try {
                        Object result = method.invoke(target, args);
                        System.out.println("  @AfterReturning, result = " + result);
                        return result;
                    } catch (java.lang.reflect.InvocationTargetException e) {
                        System.out.println("  @AfterThrowing, " + e.getCause().getMessage());
                        throw e.getCause();
                    } finally {
                        System.out.println("  @After");
                    }
                });
    }

    public static void main(String[] args) {
        StudentService service = proxyFor(new StudentServiceImpl());
        System.out.println("caller gets: " + service.createStudent("Aditya"));
        try { service.createStudent(" "); }
        catch (RuntimeException e) { System.out.println("caller gets the exception: " + e.getMessage()); }
    }
}
