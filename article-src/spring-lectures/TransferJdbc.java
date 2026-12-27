connection.setAutoCommit(false);                   // do not store after every single statement
try {
    take.executeUpdate();                          // UPDATE account SET balance = balance - 1000 ...
    give.executeUpdate();                          // UPDATE account SET balance = balance + 1000 ...
    connection.commit();                           // both together
} catch (SQLException e) {
    connection.rollback();                         // or none of them
    throw e;
}
