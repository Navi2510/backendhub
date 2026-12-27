public class ShortCircuit {
    public static void main(String[] args) {
        int a = 5, b = 10, c = 15;
        System.out.println(a < b && b < c);
        System.out.println(a > b || b < c);

        int x = 1;
        boolean p = (a > b) && (++x > 1);   // ++x does not run
        System.out.println(p + " " + x);
        boolean q = (a > b) & (++x > 1);    // ++x runs
        System.out.println(q + " " + x);
    }
}
