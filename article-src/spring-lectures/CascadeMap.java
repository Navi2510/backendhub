@Entity
public class Department {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;

    @OneToMany(mappedBy = "department", cascade = {CascadeType.PERSIST, CascadeType.REMOVE})
    private List<Student> students = new ArrayList<>();
    // addStudent as in lecture 30
}

@Transactional
public void createDepartment() {
    Department physics = new Department("Physics");
    for (String name : List.of("Adity", "Rohit", "Rohan", "Sonika"))
        physics.addStudent(new Student(name));

    departmentRepository.save(physics);            // one call: 1 department and 4 students
}
