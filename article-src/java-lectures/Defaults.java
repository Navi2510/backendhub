public class Defaults {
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
}
