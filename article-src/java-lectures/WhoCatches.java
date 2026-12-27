public class WhoCatches {
    public static void main(String[] args) {
        System.out.println("main: start");
        try {
            methodA(5, 0);
            System.out.println("main: after methodA");
        } catch (ArithmeticException e) {
            System.out.println("main: caught " + e.getMessage());
        }
        System.out.println("main: end");
    }

    static void methodA(int a, int b) {
        methodB(a, b);
        System.out.println("A: after methodB");
    }

    static void methodB(int a, int b) {
        System.out.println("B: before");
        System.out.println(a / b);
        System.out.println("B: after");
    }
}
