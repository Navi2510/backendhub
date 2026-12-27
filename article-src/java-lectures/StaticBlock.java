public class StaticBlock {
    public static void main(String[] args) {
        System.out.println("main starts");
        Student s1 = new Student();
        Student s2 = new Student();
        System.out.println(Student.college);
    }
}

class Student {
    static String college;

    static {
        college = "IIT Guwahati";
        System.out.println("static block");
    }
    Student() {
        System.out.println("constructor");
    }
}
