public class TemplateMethod {
    static abstract class QueryTemplate {
        final void run() {                         // the fixed order
            System.out.println("open connection");
            System.out.println("  " + sql());
            System.out.println("  " + handleResult());
            System.out.println("close everything");
        }
        abstract String sql();                     // the gaps
        abstract String handleResult();
    }

    static class AllStudents extends QueryTemplate {
        String sql() { return "SELECT name FROM students"; }
        String handleResult() { return "make a list of students"; }
    }

    static class DeleteStudent extends QueryTemplate {
        String sql() { return "DELETE FROM students WHERE id = 7"; }
        String handleResult() { return "count the rows"; }
    }

    public static void main(String[] args) {
        new AllStudents().run();
        new DeleteStudent().run();
    }
}
