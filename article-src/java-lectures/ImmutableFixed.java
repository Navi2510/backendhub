public class ImmutableFixed {
    public static void main(String[] args) {
        College c = new College("IIT Guwahati", "Assam");
        Student s1 = new Student("Aditya", 28, c);

        s1.getCollege().name = "IIT Bombay";          // changes only a copy
        c.name = "IIT Delhi";                         // changes only c
        System.out.println(s1.getCollege().name);
    }
}

class College {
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

    Student(String name, int age, College c) {
        this.name = name;
        this.age = age;
        this.college = new College(c.name, c.address);         // copy on the way in
    }
    public College getCollege() {
        return new College(college.name, college.address);     // copy on the way out
    }
}
