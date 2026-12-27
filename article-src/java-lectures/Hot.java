public class Hot {
    static int add(int a, int b) { return a + b; }
    public static void main(String[] args) {
        long start = System.nanoTime();
        int sum = 0;
        for (int i = 0; i < 100_000_000; i++) sum = add(sum, i);
        System.out.println(sum + " in " + (System.nanoTime() - start) / 1_000_000 + " ms");
    }
}
