public class CallByValue {
    static void addTen(int x, int y) {
        x = x + 10;
        y = y + 10;
    }

    static void addTen(Pair r) {
        r.x = r.x + 10;
        r.y = r.y + 10;
    }

    public static void main(String[] args) {
        int x = 4, y = 5;
        addTen(x, y);
        System.out.println(x + " " + y);

        Pair r1 = new Pair(4, 5);
        addTen(r1);
        System.out.println(r1.x + " " + r1.y);
    }
}

class Pair {
    int x, y;
    Pair(int x, int y) { this.x = x; this.y = y; }
}
