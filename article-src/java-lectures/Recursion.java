public class Recursion {
    public static void main(String[] args) {
        printNum(5);
        System.out.println();
        System.out.println(fib(5));
    }

    static void printNum(int n) {
        if (n == 0) return;                // base case
        printNum(n - 1);                   // recursive call
        System.out.print(n + " ");
    }

    static int fib(int n) {
        if (n == 0 || n == 1) return 1;    // base case
        int x = fib(n - 1);
        int y = fib(n - 2);
        return x + y;
    }
}
