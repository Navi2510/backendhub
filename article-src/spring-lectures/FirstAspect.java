@Aspect                                            // this class contains advice
@Component                                         // and Spring shall know it
public class LoggingAspect {

    @Before("execution(* in.strikes.aopDemo.service.StudentService.createStudent(..))")
    public void logBefore(JoinPoint joinPoint) {
        System.out.println(joinPoint.getSignature().getName() + " is going to run with "
                + Arrays.toString(joinPoint.getArgs()));
    }
}
