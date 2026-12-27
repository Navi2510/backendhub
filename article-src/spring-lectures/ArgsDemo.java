public class ArgsDemo {
    static void run(String... args) {                 // zero, one or many
        System.out.println(args.length + " arguments");
        for (String a : args) System.out.println("  " + a);
    }

    public static void main(String[] args) {
        run();
        run("hello");
        run("--provider=Razorpay", "--retry=3");
    }
}
