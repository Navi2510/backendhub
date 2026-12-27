public class ResourceNotFoundException extends RuntimeException {
    public ResourceNotFoundException(String message) { super(message); }
}

public class DuplicateResourceException extends RuntimeException {
    public DuplicateResourceException(String message) { super(message); }
}

@Service
public class StudentService {
    // ...
    public StudentResponseDto getStudent(Long id) {
        Student student = studentRepository.findByIdAndDeletedFalse(id)
                .orElseThrow(() -> new ResourceNotFoundException("Student with id " + id + " not found"));
        return mapToDto(student);
    }

    public StudentResponseDto createStudent(CreateStudentRequestDto request) {
        if (studentRepository.existsByEmail(request.getEmail()))
            throw new DuplicateResourceException("Student with email " + request.getEmail() + " exists");
        return mapToDto(studentRepository.save(mapToEntity(request)));
    }
}
