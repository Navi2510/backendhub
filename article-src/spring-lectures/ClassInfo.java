import java.lang.annotation.*;

public class ClassInfo {
    @Retention(RetentionPolicy.RUNTIME)
    @interface Component { }                     // our own, only to show the idea

    @Component
    static class Student {
        private String name;
        private int age;
        Student() { }
        void getAttendance() { }
        void print() { }
    }

    public static void main(String[] args) {
        Class<Student> c = Student.class;        // not a student, but everything about the class
        System.out.println("name: " + c.getSimpleName());
        System.out.println("fields: " + c.getDeclaredFields().length);
        System.out.println("methods: " + c.getDeclaredMethods().length);
        System.out.println("constructors: " + c.getDeclaredConstructors().length);
        System.out.println("has @Component? " + c.isAnnotationPresent(Component.class));
    }
}
