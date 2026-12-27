public class StaticDemo {
    public static void main(String[] args) {
        Student.college = "IIT Guwahati";
        Student s1 = new Student("Aditya", 101);
        Student s2 = new Student("Rohit", 102);
        s1.print();
        s2.print();

        Student.college = "IIT Kharagpur";
        s1.print();
        s2.print();
    }
}

class Student {
    String name;
    int rollNo;
    static String college;           // one for the whole class

    Student(String name, int rollNo) {
        this.name = name;
        this.rollNo = rollNo;
    }
    void print() {
        System.out.println(name + " " + rollNo + " " + college);
    }
}
