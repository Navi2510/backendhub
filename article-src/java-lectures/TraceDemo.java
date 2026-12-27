public class TraceDemo {
    public static void main(String[] args) {
        methodA(5, 0);
    }

    static void methodA(int a, int b) {
        methodB(a, b);
    }

    static void methodB(int a, int b) {
        System.out.println(a / b);
    }
}
