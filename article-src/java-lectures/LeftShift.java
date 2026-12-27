public class LeftShift {
    public static void main(String[] args) {
        int g = 1;
        System.out.println(g << 1);
        System.out.println(g << 30);
        System.out.println(g << 31);
        System.out.println(g << 32);   // same as g << 0
        System.out.println(g << 33);   // same as g << 1

        byte b = 1;
        b = (byte) (b << 7);
        System.out.println(b);
        System.out.println(b << 1);            // seen as an int
        System.out.println((byte) (b << 1));   // cut to 8 bits
    }
}
