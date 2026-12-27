public class Functions {
    public static void main(String[] args) {
        greet();
        sayHello("Rohit");
        System.out.println(getNumber());
        int result = multiply(2, 4);
        System.out.println(result);
    }

    static void greet() {                    // no input, no output
        System.out.println("Hello");
    }

    static void sayHello(String name) {      // input, no output
        System.out.println("Hello " + name);
    }

    static int getNumber() {                 // no input, output
        return 10;
    }

    static int multiply(int a, int b) {      // input and output
        return a * b;
    }
}
