public interface StudentRepository extends JpaRepository<Student, Long> { }

@Service
public class StudentService {
    private final StudentRepository studentRepository;

    public StudentService(StudentRepository studentRepository) {
        this.studentRepository = studentRepository;
    }

    public Student createStudent(Student student) {
        return studentRepository.save(student);
    }

    public Optional<Student> getStudent(Long id) {
        return studentRepository.findById(id);
    }

    public List<Student> getAllStudents() {
        return studentRepository.findAll();
    }

    public Optional<Student> updateStudent(Long id, Student request) {
        Optional<Student> existing = studentRepository.findById(id);
        if (existing.isEmpty()) return Optional.empty();

        Student student = existing.get();              // the row from the database
        student.setName(request.getName());            // the new values from the body
        student.setEmail(request.getEmail());
        student.setAge(request.getAge());
        student.setRollNumber(request.getRollNumber());
        student.setSubject(request.getSubject());
        return Optional.of(studentRepository.save(student));
    }

    public boolean deleteStudent(Long id) {
        if (!studentRepository.existsById(id)) return false;
        studentRepository.deleteById(id);
        return true;
    }
}
