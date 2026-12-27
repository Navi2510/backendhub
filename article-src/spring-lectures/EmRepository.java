@Repository
public class StudentRepository {
    @PersistenceContext
    private EntityManager entityManager;

    public void save(Student student)  { entityManager.persist(student); }
    public Student findById(Long id)   { return entityManager.find(Student.class, id); }
    public void remove(Student student){ entityManager.remove(student); }
}

@Service
public class StudentService {
    private final StudentRepository repository;
    // constructor

    @Transactional
    public void create(Student student) { repository.save(student); }

    public Student get(Long id) { return repository.findById(id); }

    @Transactional
    public void update(Long id, Student request) {
        Student student = repository.findById(id);
        student.setName(request.getName());
        student.setAge(request.getAge());
    }                                                      // no save, and still it is stored!

    @Transactional
    public void delete(Long id) {
        Student student = repository.findById(id);
        if (student == null) throw new ResourceNotFoundException("Student " + id + " not found");
        repository.remove(student);
    }
}
