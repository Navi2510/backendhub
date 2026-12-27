@Repository
public class StudentRepository {
    private final JdbcTemplate jdbc;
    private final RowMapper<Student> mapper = new StudentRowMapper();

    public StudentRepository(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    public boolean create(Student s) {
        String sql = "INSERT INTO students (name, email, age) VALUES (?, ?, ?)";
        return jdbc.update(sql, s.getName(), s.getEmail(), s.getAge()) == 1;
    }

    public boolean update(long id, Student s) {
        String sql = "UPDATE students SET name = ?, email = ?, age = ? WHERE id = ?";
        return jdbc.update(sql, s.getName(), s.getEmail(), s.getAge(), id) == 1;
    }

    public boolean delete(long id) {
        return jdbc.update("DELETE FROM students WHERE id = ?", id) == 1;
    }

    public List<Student> findAll() {
        return jdbc.query("SELECT id, name, email, age FROM students", mapper);
    }

    public Student findById(long id) {
        return jdbc.queryForObject("SELECT id, name, email, age FROM students WHERE id = ?", mapper, id);
    }
}
