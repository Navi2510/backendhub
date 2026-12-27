public class Copies {
    public static void main(String[] args) {
        Pair r1 = new Pair(4, 5);
        Pair r2 = new Pair(r1);      // a new object with the same values
        Pair r3 = r1;                // the same object, one more reference

        r3.x = 14;
        System.out.println("r1.x = " + r1.x);
        System.out.println("r2.x = " + r2.x);
        System.out.println("r3.x = " + r3.x);
    }
}

class Pair {
    int x, y;
    Pair(int x, int y) { this.x = x; this.y = y; }

    Pair(Pair r) {                   // copy constructor
        this.x = r.x;
        this.y = r.y;
    }
}
