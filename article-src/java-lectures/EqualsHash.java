import java.util.Objects;

public class EqualsHash {
    public static void main(String[] args) {
        Student s1 = new Student("Aditya", 28);
        Student s2 = new Student("Aditya", 28);

        System.out.println(s1);
        System.out.println(s1 == s2);
        System.out.println(s1.equals(s2));
        System.out.println(s1.hashCode() == s2.hashCode());
        System.out.println(s1.equals(null));
    }
}

class Student {
    String name;
    int age;

    Student(String name, int age) {
        this.name = name;
        this.age = age;
    }

    @Override
    public String toString() {
        return name + ", " + age;
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;                       // the same object
        if (obj == null) return false;                      // nothing to compare
        if (getClass() != obj.getClass()) return false;     // another class

        Student s = (Student) obj;
        return age == s.age && Objects.equals(name, s.name);
    }

    @Override
    public int hashCode() {
        return Objects.hash(name, age);
    }
}
