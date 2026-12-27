import java.util.*;

public class StudentTwoRules {
    static class Student implements Comparable<Student> {
        String name;
        int marks;
        Student(String name, int marks) { this.name = name; this.marks = marks; }

        @Override
        public int compareTo(Student other) {
            if (this.marks != other.marks) return Integer.compare(this.marks, other.marks);
            return this.name.compareTo(other.name);  // same marks: by name
        }
        @Override
        public String toString() { return name + " " + marks; }
    }

    public static void main(String[] args) {
        List<Student> list = new ArrayList<>(List.of(new Student("Aditya", 95),
                new Student("Rohit", 85), new Student("Rohan", 56), new Student("Monu", 85)));
        Collections.sort(list);
        System.out.println(list);
    }
}
