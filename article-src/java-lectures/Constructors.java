public class Constructors {
    public static void main(String[] args) {
        Student s1 = new Student();
        Student s2 = new Student("Rohit", 28, 102, "IIT Guwahati");
        System.out.println(s1.name + " " + s1.rollNo);
        System.out.println(s2.name + " " + s2.rollNo);
    }
}

class Student {
    String name;
    int age;
    int rollNo;
    String college;

    Student() {                                              // no parameters
        name = "Aditya";
        age = 28;
        rollNo = 101;
        college = "IIT Guwahati";
    }

    Student(String n, int a, int rn, String c) {             // parameterized
        name = n;
        age = a;
        rollNo = rn;
        college = c;
    }
}
