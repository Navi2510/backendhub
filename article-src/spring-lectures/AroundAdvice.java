@Around("execution(* in.strikes.aopDemo.service.StudentService.*(..))")
public Object measure(ProceedingJoinPoint joinPoint) throws Throwable {
    long start = System.currentTimeMillis();
    try {
        return joinPoint.proceed();                // now the real method runs. Pass its result on!
    } finally {
        long ms = System.currentTimeMillis() - start;
        System.out.println(joinPoint.getSignature().getName() + " took " + ms + " ms");
    }
}
