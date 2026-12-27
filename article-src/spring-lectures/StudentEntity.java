@Entity                                                    // Hibernate looks after this class
@Table(name = "students")                                  // without it the table is called student
public class Student {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)    // the database counts by itself
    private Long id;

    @Column(name = "student_name", nullable = false, length = 100)
    private String name;

    @Column(nullable = false, unique = true, length = 150)
    private String email;

    private Integer age;

    @Column(precision = 5, scale = 2)                      // 5 digits, 2 of them after the point: 100.00
    private BigDecimal percentage;

    private LocalDate dateOfBirth;

    @Enumerated(EnumType.STRING)
    private StudentStatus status;                          // ACTIVE, INACTIVE, SUSPENDED

    @Transient
    private String displayName;                            // only in Java, no column

    public Student() { }                                   // Hibernate needs this one
    // constructor with parameters, getters and setters
}
