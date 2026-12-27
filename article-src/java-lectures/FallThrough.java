public class FallThrough {
    public static void main(String[] args) {
        int i = 1;
        switch (i) {
            case 1:
                System.out.println("i is 1");
            case 2:
                System.out.println("i is 2");
            case 3:
                System.out.println("i is 3");
            default:
                System.out.println("default");
        }
    }
}
