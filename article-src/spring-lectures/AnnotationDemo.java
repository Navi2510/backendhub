import java.lang.annotation.*;
import java.lang.reflect.Method;

public class AnnotationDemo {
    @Target(ElementType.METHOD)
    @Retention(RetentionPolicy.RUNTIME)
    @interface TrackExecutionTime {
        long warnAfter() default 2000;
        String operation() default "";
    }

    static class Report {
        @TrackExecutionTime(warnAfter = 10, operation = "yearly report")
        public void create() throws Exception { Thread.sleep(30); }

        @TrackExecutionTime
        public void show() { }

        public void other() { }
    }

    static void run(Object target, String name) throws Exception {
        Method m = target.getClass().getMethod(name);
        TrackExecutionTime track = m.getAnnotation(TrackExecutionTime.class);
        long start = System.currentTimeMillis();
        m.invoke(target);
        long ms = System.currentTimeMillis() - start;
        if (track == null) { System.out.println(name + ": not marked"); return; }
        String shown = track.operation().isBlank() ? name : track.operation();
        System.out.println(shown + ": " + (ms >= track.warnAfter() ? "SLOW" : "ok"));
    }

    public static void main(String[] args) throws Exception {
        for (String name : new String[]{"create", "show", "other"}) run(new Report(), name);
    }
}
