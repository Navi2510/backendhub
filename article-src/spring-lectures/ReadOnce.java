import java.io.*;
import java.nio.charset.StandardCharsets;

public class ReadOnce {
    public static void main(String[] args) throws IOException {
        InputStream body = new FilterInputStream(new ByteArrayInputStream("{\"id\":1}".getBytes())) {
            @Override public boolean markSupported() { return false; }          // like a network stream
        };
        System.out.println("filter reads:     [" + new String(body.readAllBytes()) + "]");
        System.out.println("controller reads: [" + new String(body.readAllBytes()) + "]");

        byte[] copy = "{\"id\":1}".getBytes(StandardCharsets.UTF_8);            // keep the bytes
        for (int i = 1; i <= 2; i++)
            System.out.println("new stream " + i + ":     [" + new String(new ByteArrayInputStream(copy).readAllBytes()) + "]");
    }
}
