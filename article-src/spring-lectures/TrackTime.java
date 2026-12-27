@Target(ElementType.METHOD)                        // may only stand on methods
@Retention(RetentionPolicy.RUNTIME)                // and is still there when the program runs
public @interface TrackExecutionTime {
    long warnAfter() default 2000;                 // milliseconds
    String operation() default "";
}

@Service
public class StudentService {
    @TrackExecutionTime(warnAfter = 1500, operation = "Create a new student")
    public Student createStudent(Student student) { /* only the real work */ return student; }

    @TrackExecutionTime                            // the defaults
    public String getStudent() { return "All students"; }
}
