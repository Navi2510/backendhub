public class LambdaForms {
    interface Add    { int apply(int a, int b); }
    interface Square { int apply(int x); }
    interface Greet  { void run(); }

    public static void main(String[] args) {
        Add add = (a, b) -> a + b;                   // two parameters
        Square square = x -> x * x;                  // one: no brackets needed
        Greet greet = () -> System.out.println("Hello");   // none
        Add big = (a, b) -> {                        // several lines
            int sum = a + b;
            return sum * 100;
        };
        System.out.println(add.apply(2, 3) + " " + square.apply(5) + " " + big.apply(2, 3));
        greet.run();
    }
}
