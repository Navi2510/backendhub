public class RawRequest {
    public static void main(String[] args) {
        String raw = """
                GET /users?id=1&name=Aditya HTTP/1.1
                Host: localhost:8080
                Accept: application/json
                """;                                       // this is all that arrives: text

        String[] lines = raw.split("\n");
        String[] first = lines[0].split(" ");
        String method = first[0];
        String[] url = first[1].split("\\?");
        System.out.println("method: " + method);
        System.out.println("path: " + url[0]);
        for (String pair : url[1].split("&")) System.out.println("parameter: " + pair);
        for (int i = 1; i < lines.length; i++) System.out.println("header: " + lines[i]);

        if (method.equals("GET") && url[0].equals("/users")) System.out.println("-> call getUsers()");
    }
}
