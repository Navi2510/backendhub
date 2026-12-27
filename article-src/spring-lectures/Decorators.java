public class Decorators {
    interface StudentService { void createStudent(String name); }

    static class StudentServiceImpl implements StudentService {              // only the real work
        public void createStudent(String name) { System.out.println("    saved " + name); }
    }

    static class LoggingDecorator implements StudentService {
        private final StudentService inner;
        LoggingDecorator(StudentService inner) { this.inner = inner; }
        public void createStudent(String name) {
            System.out.println("  log: start");
            inner.createStudent(name);
            System.out.println("  log: end");
        }
    }

    static class TimeDecorator implements StudentService {
        private final StudentService inner;
        TimeDecorator(StudentService inner) { this.inner = inner; }
        public void createStudent(String name) {
            long start = System.nanoTime();
            inner.createStudent(name);
            System.out.println("time measured: " + (System.nanoTime() - start > 0));
        }
    }

    public static void main(String[] args) {
        StudentService service = new TimeDecorator(new LoggingDecorator(new StudentServiceImpl()));
        service.createStudent("Aditya");                                     // the caller notices nothing
    }
}
