public class TryCatch {
    public static void main(String[] args) {
        System.out.println("step 1");
        try {
            int a = 5;
            int b = 0;
            System.out.println(a / b);
            System.out.println("not reached");
        } catch (ArithmeticException e) {
            System.out.println("Division by zero is not allowed");
            System.out.println(e.getMessage());
        }
        System.out.println("step 2");
    }
}
