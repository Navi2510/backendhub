public class OwnFunctional {
    @FunctionalInterface
    interface Calculator {
        int calculate(int a, int b);
    }

    static void print(int a, int b, Calculator c) {
        System.out.println(c.calculate(a, b));
    }

    public static void main(String[] args) {
        Calculator add = (a, b) -> a + b;            // a lambda in a variable
        print(5, 4, add);
        print(5, 4, (a, b) -> a * b);                // or directly
    }
}
