public class FinallyDemo {
    static void divide(int a, int b) {
        try {
            System.out.println(a / b);
        } catch (ArithmeticException e) {
            System.out.println("not allowed");
        } finally {
            System.out.println("finally");
        }
    }

    public static void main(String[] args) {
        divide(5, 2);
        divide(5, 0);
    }
}
