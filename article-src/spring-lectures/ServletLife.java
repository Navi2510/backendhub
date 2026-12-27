public class ServletLife {
    static class HttpServlet {                               // the parent, already written for you
        void init() { }
        void destroy() { }
        void doGet() { System.out.println("405"); }
        void doPost() { System.out.println("405"); }
        void service(String method) {
            if (method.equals("GET")) doGet();
            else if (method.equals("POST")) doPost();
        }
    }
    static class HelloServlet extends HttpServlet {          // your part
        HelloServlet() { System.out.println("constructor"); }
        void init()    { System.out.println("init"); }
        void doGet()   { System.out.println("  doGet: hello"); }
        void destroy() { System.out.println("destroy"); }
    }

    public static void main(String[] args) {                 // we play Tomcat
        HttpServlet servlet = null;
        for (String request : new String[]{"GET", "GET", "POST"}) {
            if (servlet == null) { servlet = new HelloServlet(); servlet.init(); }   // first time only
            System.out.println("request " + request);
            servlet.service(request);
        }
        servlet.destroy();                                   // Tomcat is shut down
    }
}
