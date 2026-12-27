import java.io.*;
import java.net.*;

public class TinyServer {
    public static void main(String[] args) throws Exception {
        try (ServerSocket server = new ServerSocket(0)) {        // 0 = any free port
            Thread browser = new Thread(() -> ask(server.getLocalPort()));
            browser.start();

            try (Socket client = server.accept()) {              // waits for a request
                BufferedReader in = new BufferedReader(new InputStreamReader(client.getInputStream()));
                String line = in.readLine();                     // GET /courses HTTP/1.1
                System.out.println("server got: " + line);
                String path = line.split(" ")[1];                // cut it up by hand

                String body;
                if (path.equals("/courses")) body = "Java, Spring Boot";
                else if (path.equals("/orders")) body = "no orders";
                else body = "nothing here";

                String response = "HTTP/1.1 200 OK\r\n"          // build it by hand
                        + "Content-Type: text/plain\r\n"
                        + "Content-Length: " + body.length() + "\r\n\r\n" + body;
                client.getOutputStream().write(response.getBytes());
            }
            browser.join();
        }
    }

    static void ask(int port) {                                  // plays the browser
        try (Socket s = new Socket("localhost", port)) {
            s.getOutputStream().write("GET /courses HTTP/1.1\r\nHost: localhost\r\n\r\n".getBytes());
            BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
            in.lines().forEach(l -> System.out.println("browser got: " + l));
        } catch (IOException e) {
            System.out.println(e);
        }
    }
}
