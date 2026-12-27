public class NestedTry {
    public static void main(String[] args) {
        System.out.println("outer starts");
        try {
            try {
                System.out.println(5 / 0);
            } catch (NullPointerException e) {
                System.out.println("inner catch");
            }
            System.out.println("behind the inner try");
        } catch (ArithmeticException e) {
            System.out.println("outer catch: " + e.getMessage());
        }
        System.out.println("outer ends");
    }
}
