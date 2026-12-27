@Service
public class StudentService {
    private final StudentRepository studentRepository;
    // constructor as before

    public StudentResponseDto createStudent(CreateStudentRequestDto request) {
        Student student = mapToEntity(request);
        student.setCreatedAt(LocalDateTime.now());          // we decide this, not the client
        student.setUpdatedAt(LocalDateTime.now());
        return mapToDto(studentRepository.save(student));
    }

    public List<StudentResponseDto> getAllStudents() {
        return studentRepository.findByDeletedFalse().stream().map(this::mapToDto).toList();
    }

    private Student mapToEntity(CreateStudentRequestDto request) {
        Student student = new Student();
        student.setName(request.getName());
        student.setAge(request.getAge());
        student.setEmail(request.getEmail());
        student.setRollNumber(request.getRollNumber());
        student.setSubject(request.getSubject());
        return student;
    }

    private StudentResponseDto mapToDto(Student student) {
        StudentResponseDto dto = new StudentResponseDto();
        dto.setId(student.getId());
        dto.setName(student.getName());
        dto.setAge(student.getAge());
        dto.setEmail(student.getEmail());
        dto.setMessage("Student saved successfully");
        return dto;
    }
}
