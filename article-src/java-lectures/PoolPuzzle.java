public class PoolPuzzle {
    public static void main(String[] args) {
        String a = "ja" + "va";
        String b = "java";
        System.out.println(a == b);             // 1

        String c = "ja";
        String d = c + "va";
        System.out.println(d == b);             // 2

        String e = b;
        System.out.println(e == b);             // 3

        System.out.println(d.equals(b));        // 4
    }
}
