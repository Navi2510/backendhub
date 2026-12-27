public class StudentRepository {
    private static final String URL = "jdbc:mysql://localhost:3306/student_db";
    private static final String USER = "root";
    private static final String PASSWORD = "root123";

    public Student findById(long id) {
        String sql = "SELECT id, name, email, age FROM students WHERE id = ?";

        try (Connection connection = DriverManager.getConnection(URL, USER, PASSWORD);
             PreparedStatement statement = connection.prepareStatement(sql)) {

            statement.setLong(1, id);                              // the first ? is number 1
            try (ResultSet rows = statement.executeQuery()) {
                return rows.next() ? mapRow(rows) : null;          // step to the first row
            }
        } catch (SQLException e) {
            throw new RuntimeException("could not read student " + id, e);
        }                                                          // all three are closed by now
    }

    private Student mapRow(ResultSet rows) throws SQLException {   // one row -> one object
        Student student = new Student();
        student.setId(rows.getLong("id"));
        student.setName(rows.getString("name"));
        student.setEmail(rows.getString("email"));
        student.setAge(rows.getInt("age"));
        return student;
    }
}
