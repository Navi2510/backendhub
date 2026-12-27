import java.io.*;

public class ThrowsDemo {
    static void readFile() throws FileNotFoundException {
        FileReader fr = new FileReader("does-not-exist.txt");
    }

    public static void main(String[] args) {
        try {
            readFile();
        } catch (FileNotFoundException e) {
            System.out.println("File not found");
        }
    }
}
