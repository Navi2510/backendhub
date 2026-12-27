public class CloneDemo {
    public static void main(String[] args) throws CloneNotSupportedException {
        Student s1 = new Student("Aditya", 28);
        Student s2 = (Student) s1.clone();

        s2.name = "Rohit";
        System.out.println(s1.name + " " + s1.age);
        System.out.println(s2.name + " " + s2.age);
    }
}

class Student implements Cloneable {
    String name;
    int age;

    Student(String name, int age) {
        this.name = name;
        this.age = age;
    }

    @Override
    protected Object clone() throws CloneNotSupportedException {
        return super.clone();
    }
}
