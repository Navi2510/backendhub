import java.util.*;

public class StudentSort {
    static class Student implements Comparable<Student> {
        String name;
        int marks;
        Student(String name, int marks) { this.name = name; this.marks = marks; }

        @Override
        public int compareTo(Student other) {
            return this.marks - other.marks;         // ascending
        }
        @Override
        public String toString() { return name + " " + marks; }
    }

    public static void main(String[] args) {
        List<Student> list = new ArrayList<>();
        list.add(new Student("Aditya", 95));
        list.add(new Student("Rohit", 85));
        list.add(new Student("Rohan", 56));

        Collections.sort(list);
        System.out.println(list);
    }
}
