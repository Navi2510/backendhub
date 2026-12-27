public class WhileDemo {
    public static void main(String[] args) {
        int i = 1;
        while (i <= 5) {
            System.out.print(i + " ");
            i++;
        }
        System.out.println();

        i = 11;
        while (i <= 10) {                    // false at once
            System.out.println("while: " + i);
            i++;
        }
        do {
            System.out.println("do-while: " + i);
            i++;
        } while (i <= 10);
    }
}
