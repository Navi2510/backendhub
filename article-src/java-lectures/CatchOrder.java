public class CatchOrder {
    static void run(Object value, int b) {
        try {
            String s = (String) value;
            System.out.println(s.length() / b);
        } catch (ArithmeticException | NullPointerException e) {
            System.out.println("bad values: " + e.getClass().getSimpleName());
        } catch (Exception e) {
            System.out.println("something else: " + e.getClass().getSimpleName());
        }
    }

    public static void main(String[] args) {
        run("hello", 0);
        run(null, 1);
        run(42, 1);
    }
}
