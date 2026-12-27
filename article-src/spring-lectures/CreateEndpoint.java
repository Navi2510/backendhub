@RestController
@RequestMapping("/api/students")                         // the common beginning of all URLs
public class StudentController {
    private final StudentService studentService;

    public StudentController(StudentService studentService) {
        this.studentService = studentService;
    }

    @PostMapping("/create")                              // POST /api/students/create
    public ResponseEntity<Student> createStudent(@RequestBody Student student) {
        Student created = studentService.createStudent(student);
        return ResponseEntity.status(HttpStatus.CREATED).body(created);
    }
}

@Service
public class StudentService {
    private final StudentRepository studentRepository;

    public StudentService(StudentRepository studentRepository) {
        this.studentRepository = studentRepository;
    }

    public Student createStudent(Student student) {
        return studentRepository.saveStudent(student);
    }
}

@Component                                               // becomes an interface in lecture 12
public class StudentRepository {
    public Student saveStudent(Student student) {
        return student;                                  // no database yet
    }
}
