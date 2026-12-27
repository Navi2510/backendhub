import java.util.Scanner;

public class ScannerDemo {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String name = sc.nextLine();
        int age = sc.nextInt();
        double marks = sc.nextDouble();

        System.out.println(name + ", " + age + ", " + marks);
    }
}
