@Entity
public class Student {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;

    @ManyToOne(optional = false)                               // many students, one department
    @JoinColumn(name = "department_id", nullable = false)      // the foreign key column
    private Department department;
}

@Entity
public class Department {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;

    @OneToMany(mappedBy = "department")                        // name of the FIELD in Student
    private List<Student> students = new ArrayList<>();

    public void addStudent(Student student) {                  // both sides at once
        students.add(student);
        student.setDepartment(this);
    }

    public void removeStudent(Student student) {
        students.remove(student);
        student.setDepartment(null);
    }
}
