public class Labels {
    public static void main(String[] args) {
        outer:
        for (int i = 1; i <= 10; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print("* ");
                if (j >= 3) {
                    break outer;       // leaves both loops
                }
            }
            System.out.println();
        }
    }
}
