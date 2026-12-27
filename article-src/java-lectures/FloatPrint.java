public class FloatPrint {
    public static void main(String[] args) {
        float a = 8.125f;
        float b = 0.7f;
        System.out.println(a);
        System.out.println(b);
        System.out.printf("%.20f%n", a);   // show 20 decimal places
        System.out.printf("%.20f%n", b);
    }
}
