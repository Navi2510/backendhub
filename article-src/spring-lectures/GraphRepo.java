// 1. in a Spring Data repository (lecture 32)
public interface StudentRepository extends JpaRepository<Student, Long> {
    @EntityGraph(attributePaths = {"department", "profile"})
    List<Student> findAll();
}

// 2. with the EntityManager
public List<Student> findAllWithDepartment() {
    return entityManager
            .createQuery("SELECT s FROM Student s JOIN FETCH s.department", Student.class)
            .getResultList();
}
