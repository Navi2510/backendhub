import java.util.*;

public class MiniAuto {
    static Map<String, Object> beans = new LinkedHashMap<>();

    static boolean onClasspath(String name) {               // the idea of @ConditionalOnClass
        try { Class.forName(name); return true; }
        catch (ClassNotFoundException e) { return false; }
    }

    static void auto(String neededClass, String bean, Object standard) {
        if (!onClasspath(neededClass)) System.out.println(bean + ": library is missing, skipped");
        else if (beans.containsKey(bean)) System.out.println(bean + ": you have your own, skipped");
        else { beans.put(bean, standard); System.out.println(bean + ": standard bean created"); }
    }

    public static void main(String[] args) {
        beans.put("random", new Random(7));                 // your own bean comes first

        auto("java.util.Scanner", "scanner", new Scanner("hello"));
        auto("java.util.Random", "random", new Random());
        auto("org.apache.catalina.startup.Tomcat", "tomcat", "a web server");
    }
}
