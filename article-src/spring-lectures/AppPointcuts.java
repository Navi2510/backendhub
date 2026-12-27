public class ApplicationPointcuts {

    @Pointcut("within(in.strikes.aopDemo.controller..*)")
    public void controllerLayer() { }              // the body stays empty, only the name counts

    @Pointcut("within(in.strikes.aopDemo.service..*)")
    public void serviceLayer() { }

    @Pointcut("execution(public * *(..))")
    public void publicMethod() { }

    @Pointcut("serviceLayer() && publicMethod()")
    public void publicServiceMethod() { }
}

@Aspect
@Component
public class LoggingAspect {
    @Before("in.strikes.aopDemo.aspect.ApplicationPointcuts.publicServiceMethod()")
    public void log(JoinPoint joinPoint) {
        System.out.println(joinPoint.getSignature().toShortString());
    }
}
