@Entity
public class Student {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)       // the database counts itself
    private Long id;
    private String name;
    private boolean deleted = false;                          // the mark
    // the other fields, getters and setters
}

public interface StudentRepository extends JpaRepository<Student, Long> {
    Optional<Student> findByIdAndDeletedFalse(Long id);
    List<Student> findByDeletedFalse();
}

// in the service
public boolean softDeleteStudent(Long id) {
    Optional<Student> existing = studentRepository.findByIdAndDeletedFalse(id);
    if (existing.isEmpty()) return false;

    Student student = existing.get();
    student.setDeleted(true);                                 // only mark it
    studentRepository.save(student);
    return true;
}

// in the controller
@PatchMapping("/delete-soft/{id}")
public ResponseEntity<String> softDelete(@PathVariable Long id) {
    if (!studentService.softDeleteStudent(id)) return ResponseEntity.notFound().build();
    return ResponseEntity.ok("Record deleted");
}
