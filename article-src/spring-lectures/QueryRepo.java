public interface StudentRepository extends JpaRepository<Student, Long> {

    @Query("SELECT s FROM Student s WHERE s.email = :email")                 // JPQL: class and field
    Optional<Student> searchByEmail(@Param("email") String email);

    @Query("SELECT s FROM Student s JOIN s.department d WHERE d.active = true ORDER BY s.name")
    List<Student> findInActiveDepartments();

    @Query(value = "SELECT * FROM students WHERE email = :email", nativeQuery = true)   // SQL: table
    Optional<Student> searchNative(@Param("email") String email);
}
