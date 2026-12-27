import java.io.StringReader;
import java.util.*;

public class ProfileMerge {
    static final String COMMON = "spring.application.name=profile-demo\nserver.port=8080\napp.message=Hello from local";
    static final Map<String, String> FILES = Map.of(
            "dev", "server.port=9090\napp.message=Hello from dev",
            "prod", "server.port=8191\napp.message=Hello from prod");

    static Map<String, Object> start(String profile) throws Exception {
        Properties all = new Properties();
        all.load(new StringReader(COMMON));                                  // always
        all.load(new StringReader(FILES.getOrDefault(profile, "")));         // on top of it
        Map<String, Object> sorted = new TreeMap<>();
        all.forEach((k, v) -> sorted.put(k.toString(), v));
        return sorted;
    }

    public static void main(String[] args) throws Exception {
        System.out.println("none: " + start(""));
        System.out.println("dev:  " + start("dev"));
        System.out.println("prod: " + start("prod"));
    }
}
