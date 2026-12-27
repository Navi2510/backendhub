public class LostUpdate {
    static int count = 0;

    public static void main(String[] args) {
        // the three steps of count++, for two threads, in an unlucky order
        int t1 = count;          // T1 reads 0
        int t2 = count;          // T2 reads 0
        t1 = t1 + 1;             // T1 adds
        t2 = t2 + 1;             // T2 adds
        count = t1;              // T1 writes 1
        count = t2;              // T2 writes 1 again
        System.out.println(count);
    }
}
