import java.io.IOException;

public class ReadLoop {
    public static void main(String[] args) throws IOException {
        String s = "";
        int c = System.in.read();
        while (c != '\n' && c != -1) {
            s += (char) c;
            c = System.in.read();
        }
        System.out.println(s);
    }
}
