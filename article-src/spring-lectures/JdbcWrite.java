public int insert(Student student) {
    String sql = "INSERT INTO students (name, email, age) VALUES (?, ?, ?)";
    try (Connection connection = DriverManager.getConnection(URL, USER, PASSWORD);
         PreparedStatement statement = connection.prepareStatement(sql)) {
        statement.setString(1, student.getName());
        statement.setString(2, student.getEmail());
        statement.setInt(3, student.getAge());
        return statement.executeUpdate();                  // number of rows: 1
    } catch (SQLException e) {
        throw new RuntimeException("could not save the student", e);
    }
}

public int update(long id, Student student) {
    String sql = "UPDATE students SET name = ?, email = ?, age = ? WHERE id = ?";
    // the same block, four values, executeUpdate(): 0 means that there is no such id
}

public int delete(long id) {
    String sql = "DELETE FROM students WHERE id = ?";
    // the same block again, one value
}
