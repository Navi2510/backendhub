public class Overload {
    static int sum(int a, int b)           { return a + b; }
    static int sum(int a, int b, int c)    { return a + b + c; }          // different number
    static int sum(double a, double b)     { return (int) (a + b); }      // different types

    static void greet(String name, int age) {
        System.out.println("Hi " + name + ", your age is " + age);
    }
    static void greet(int age, String name) {                             // different order
        System.out.println("Your age is " + age + ", " + name);
    }

    public static void main(String[] args) {
        System.out.println(sum(2, 3));
        System.out.println(sum(3, 5, 6));
        System.out.println(sum(2.5, 3.5));
        greet("Aditya", 28);
        greet(28, "Rohit");
    }
}
