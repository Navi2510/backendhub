import java.lang.reflect.Proxy;

public class ProxyKinds {
    interface CommonService { void save(); }
    static class StudentService implements CommonService { public void save() { } }

    static class ClassProxy extends StudentService {           // CGLIB: a subclass
        @Override public void save() { System.out.println("advice"); super.save(); }
    }

    static void ask(String name, Object proxy) {
        System.out.println(name + " | is a CommonService: " + (proxy instanceof CommonService)
                + " | is a StudentService: " + (proxy instanceof StudentService));
    }

    public static void main(String[] args) {
        StudentService target = new StudentService();
        Object jdk = Proxy.newProxyInstance(ProxyKinds.class.getClassLoader(),
                new Class[]{CommonService.class}, (p, m, a) -> m.invoke(target, a));
        ask("JDK proxy  ", jdk);
        ask("class proxy", new ClassProxy());
    }
}
