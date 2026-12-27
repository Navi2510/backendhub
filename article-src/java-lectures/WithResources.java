public class WithResources {
    static class Connection implements AutoCloseable {
        private final String name;
        Connection(String name) { this.name = name; System.out.println("open " + name); }
        @Override public void close() { System.out.println("close " + name); }
    }

    public static void main(String[] args) {
        try (Connection a = new Connection("A"); Connection b = new Connection("B")) {
            System.out.println(5 / 0);
        } catch (ArithmeticException e) {
            System.out.println("catch");
        }
    }
}
