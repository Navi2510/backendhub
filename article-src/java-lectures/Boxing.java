public class Boxing {
    public static void main(String[] args) {
        int x = 10;
        Integer y = x;          // autoboxing:  Integer.valueOf(x)
        int z = y;              // unboxing:    y.intValue()
        System.out.println(y + " " + z);

        printInt(y);            // Integer given, int wanted

        Integer a = 10, b = 20;
        int sum = a + b;        // both unboxed, then added
        System.out.println(sum);
    }

    static void printInt(int n) {
        System.out.println("got " + n);
    }
}
