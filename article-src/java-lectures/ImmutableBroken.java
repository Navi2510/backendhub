public class ImmutableBroken {
    public static void main(String[] args) {
        College c = new College("IIT Guwahati", "Assam");
        Student s1 = new Student("Aditya", 28, c);

        System.out.println(s1.getCollege().name);
        s1.getCollege().name = "IIT Bombay";          // no setter was needed!
        System.out.println(s1.getCollege().name);
    }
}

class College {                                       // mutable
    String name;
    String address;

    College(String name, String address) {
        this.name = name;
        this.address = address;
    }
}

final class Student {
    private final String name;
    private final int age;
    private final College college;

    Student(String name, int age, College college) {
        this.name = name;
        this.age = age;
        this.college = college;
    }
    public College getCollege() { return college; }
}
