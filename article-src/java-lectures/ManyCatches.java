public class ManyCatches {
    static void run(String text, int b) {
        try {
            System.out.println(text.length() / b);
        } catch (ArithmeticException e) {
            System.out.println("division by zero");
        } catch (NullPointerException e) {
            System.out.println("no text");
        }
    }

    public static void main(String[] args) {
        run("hello", 1);
        run("hello", 0);
        run(null, 1);
    }
}
