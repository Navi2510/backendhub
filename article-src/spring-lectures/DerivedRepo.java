public interface StudentRepository extends JpaRepository<Student, Long> {

    Optional<Student> findByEmail(String email);

    List<Student> findByAgeGreaterThanAndActiveTrueOrderByNameAsc(int age);

    List<Student> findByNameContainingIgnoreCase(String part);

    boolean existsByEmail(String email);

    long countByDepartmentName(String departmentName);        // department.name: through the relationship

    List<Student> findTop3ByOrderByAgeDesc();                 // the three oldest
}
