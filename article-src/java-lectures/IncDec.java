public class IncDec {
    public static void main(String[] args) {
        int j = 9;
        int k = j++;                          // give first, then increase
        System.out.println(j + ", " + k);

        int l = ++j;                          // increase first, then give
        System.out.println(j + ", " + l);
    }
}
