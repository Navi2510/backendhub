public class TwoVars {
    public static void main(String[] args) {
        for (int i = 1, j = 1; i <= 10 && j <= 5; i++, j += 2) {
            System.out.println(i + " * " + j + " = " + (i * j));
        }
    }
}
