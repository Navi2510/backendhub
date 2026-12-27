public class Pattern {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) {          // one round = one line
            for (int j = 1; j <= i; j++) {      // one round = one star
                System.out.print("* ");
            }
            System.out.println();               // go to the next line
        }
    }
}
