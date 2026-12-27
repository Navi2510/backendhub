public class SuperDemo {
    public static void main(String[] args) {
        EngineeringStudent es = new EngineeringStudent("Aditya", 28, 101, "IIT Guwahati");
        es.print();
    }
}

class Student {
    String name;
    int age;
    int rollNo;

    Student(String name, int age, int rollNo) {
        this.name = name;
        this.age = age;
        this.rollNo = rollNo;
    }
    void print() {
        System.out.println(name + " " + age + " " + rollNo);
    }
}

class EngineeringStudent extends Student {
    String college;

    EngineeringStudent(String name, int age, int rollNo, String college) {
        super(name, age, rollNo);        // the parent sets its own fields
        this.college = college;
    }
    void print() {
        super.print();                   // the parent prints its part
        System.out.println(college);
    }
}
