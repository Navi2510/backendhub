public class ThreeLayers {
    record Student(String name, int age) { }

    static class StudentRepository {                       // talks to the database (here: only pretends)
        Student save(Student s) {
            System.out.println("    repository: saved " + s.name());
            return s;
        }
    }
    static class StudentService {                          // the rules
        private final StudentRepository repository;
        StudentService(StudentRepository repository) { this.repository = repository; }
        Student createStudent(Student s) {
            System.out.println("  service: rules are fine");
            return repository.save(s);
        }
    }
    static class StudentController {                       // the door
        private final StudentService service;
        StudentController(StudentService service) { this.service = service; }
        String create(Student s) {
            System.out.println("controller: POST has come in");
            return "201 Created, " + service.createStudent(s).name();
        }
    }

    public static void main(String[] args) {
        var controller = new StudentController(new StudentService(new StudentRepository()));
        System.out.println(controller.create(new Student("Aditya", 28)));
    }
}
