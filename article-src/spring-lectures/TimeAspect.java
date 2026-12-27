@Aspect
@Component
public class PerformanceAspect {

    @Around("@annotation(track)")                              // small: the name of the parameter
    public Object measure(ProceedingJoinPoint joinPoint, TrackExecutionTime track) throws Throwable {
        long start = System.currentTimeMillis();
        try {
            return joinPoint.proceed();
        } finally {
            long ms = System.currentTimeMillis() - start;
            String name = track.operation().isBlank()
                    ? joinPoint.getSignature().getName() : track.operation();
            if (ms >= track.warnAfter()) System.out.print("SLOW: ");
            System.out.println(name + " took " + ms + " ms");
        }
    }
}
