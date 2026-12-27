@Configuration
@EnableWebMvc                                      // switch on @GetMapping, @RequestBody and the rest
@ComponentScan("in.strikes")
public class WebConfig { }

public class Main {
    public static void main(String[] args) throws Exception {
        Tomcat tomcat = new Tomcat();                                      // 1. the server
        tomcat.setPort(8080);
        tomcat.getConnector();

        String docBase = new File("src/main/webapp").getAbsolutePath();    // 2. one application in it
        Context context = tomcat.addContext("", docBase);

        var springContext = new AnnotationConfigWebApplicationContext();   // 3. the container
        springContext.register(WebConfig.class);

        var dispatcher = new DispatcherServlet(springContext);             // 4. the one servlet
        Tomcat.addServlet(context, "dispatcherServlet", dispatcher);
        context.addServletMappingDecoded("/", "dispatcherServlet");        // all URLs go to it

        tomcat.start();                                                    // 5. off we go
        tomcat.getServer().await();                                        // and do not stop
    }
}
