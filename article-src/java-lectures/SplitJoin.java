import java.util.Arrays;

public class SplitJoin {
    public static void main(String[] args) {
        String names = "Aditya,Rohit,Rohan";
        String[] arr = names.split(",");
        System.out.println(Arrays.toString(arr));

        System.out.println(String.join("-", arr));

        String name = "Aditya";
        int age = 28;
        System.out.println(String.format("Hello %s, your age is %d", name, age));
    }
}
