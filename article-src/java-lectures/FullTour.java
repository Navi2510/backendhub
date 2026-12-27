public class FullTour {
    static class Student {
        String name;
        int age;
        static String college = "IIT G";

        Student(String name, int age) {
            this.name = name;
            this.age = age;
        }

        void markAttendance() { System.out.println(name + " is present"); }

        static void changeCollege(String newCollege) { college = newCollege; }
    }

    public static void main(String[] args) {
        Student s1 = new Student("Aditya", 28);
        s1.markAttendance();
        Student.changeCollege("IIT Bombay");
        System.out.println(Student.college);
    }
}
