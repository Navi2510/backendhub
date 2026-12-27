import java.io.*;

public class BufferedDemo {
    public static void main(String[] args) throws IOException {
        InputStreamReader isr = new InputStreamReader(System.in);
        BufferedReader br = new BufferedReader(isr);

        String name = br.readLine();
        int age = Integer.parseInt(br.readLine());

        System.out.println(name + " will be " + (age + 1));
    }
}
