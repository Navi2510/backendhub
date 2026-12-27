public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.name = "Aditya";
        s1.age = 28;
        s1.rollNo = 101;
        s1.college = "IIT Guwahati";

        Student s2 = new Student();
        s2.name = "Rohit";
        s2.age = 28;
        s2.rollNo = 102;
        s2.college = "IIT Guwahati";

        s1.markAttendance();
        s2.markAttendance();
        s1.print();
        s2.print();
    }
}

class Student {
    String name;                 // characteristics
    int age;
    int rollNo;
    String college;

    void markAttendance() {      // behaviour
        System.out.println("Attendance marked by " + name);
    }
    void print() {
        System.out.println(name + ", " + age + ", " + rollNo + ", " + college);
    }
}
