public class InheritDemo {
    public static void main(String[] args) {
        EngineeringStudent es = new EngineeringStudent();
        es.markAttendance();       // came from Student
        es.attendLab();            // its own
    }
}

class Student {
    public void markAttendance() {
        System.out.println("Attendance marked");
    }
}

class EngineeringStudent extends Student {
    public void attendLab() {
        System.out.println("Lab attended");
    }
}
