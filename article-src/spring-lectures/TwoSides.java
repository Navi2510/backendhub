import java.util.*;

public class TwoSides {
    static class Department {
        String name; List<Student> students = new ArrayList<>();
        Department(String name) { this.name = name; }
        void addStudent(Student s) { students.add(s); s.department = this; }
    }
    static class Student { String name; Department department; Student(String name) { this.name = name; } }

    public static void main(String[] args) {
        Department cse = new Department("CSE");
        Student rohan = new Student("Rohan");

        rohan.department = cse;                               // only one side
        System.out.println(rohan.department.name + " has " + cse.students.size() + " students");

        Student monika = new Student("Monika");
        cse.addStudent(monika);                               // the helper method
        System.out.println(monika.department.name + " has " + cse.students.size() + " students");
    }
}
