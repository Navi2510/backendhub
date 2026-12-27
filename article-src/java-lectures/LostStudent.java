import java.util.*;

public class LostStudent {
    static class Student implements Comparable<Student> {
        String name;
        int marks;
        Student(String name, int marks) { this.name = name; this.marks = marks; }
        public int compareTo(Student other) { return Integer.compare(marks, other.marks); }
        public String toString() { return name + " " + marks; }
    }

    public static void main(String[] args) {
        Student s1 = new Student("Aditya", 95);
        Student s2 = new Student("Rohit", 95);

        Set<Student> tree = new TreeSet<>();
        tree.add(s1);
        System.out.println(tree.add(s2) + " " + tree);

        Set<Student> hash = new HashSet<>(List.of(s1, s2));
        System.out.println(hash.size());
    }
}
