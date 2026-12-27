public class StackFull {
    static int calls = 0;

    static void f1() {
        calls++;
        f1();                       // no base case
    }

    public static void main(String[] args) {
        try {
            f1();
        } catch (StackOverflowError e) {
            System.out.println("The stack is full");
            System.out.println("more than 1000 calls: " + (calls > 1000));
        }
    }
}
