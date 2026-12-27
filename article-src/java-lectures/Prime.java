public class Prime {
    public static void main(String[] args) {
        int p = 9;
        int i;
        for (i = 2; i < p; i++) {
            if (p % i == 0) {
                System.out.println(p + " is not prime, divided by " + i);
                break;                 // no need to look further
            }
        }
        if (i == p) {                  // the loop was never broken
            System.out.println(p + " is prime");
        }
    }
}
