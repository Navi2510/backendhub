public class CtorChain {
    public static void main(String[] args) {
        Student s1 = new Student();
        System.out.println(s1.name + " " + s1.age + " " + s1.rollNo + " " + s1.college);
    }
}

class Student {
    String name;
    int age;
    int rollNo;
    String college;

    Student() {
        this("Anonymous");
        System.out.println("1st constructor");
    }
    Student(String name) {
        this(name, 0);
        System.out.println("2nd constructor");
    }
    Student(String name, int age) {
        this(name, age, 0);
        System.out.println("3rd constructor");
    }
    Student(String name, int age, int rollNo) {
        this(name, age, rollNo, "Anonymous");
        System.out.println("4th constructor");
    }
    Student(String name, int age, int rollNo, String college) {
        this.name = name;
        this.age = age;
        this.rollNo = rollNo;
        this.college = college;
        System.out.println("5th constructor");
    }
}
