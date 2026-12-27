@AfterReturning(pointcut = "execution(* in.strikes.aopDemo.service.StudentService.*(..))",
                returning = "result")                          // same name as the parameter
public void afterSuccess(JoinPoint joinPoint, Object result) {
    System.out.println(joinPoint.getSignature().getName() + " returned " + result);
}

@AfterThrowing(pointcut = "execution(* in.strikes.aopDemo.service.StudentService.*(..))",
               throwing = "ex")
public void afterFailure(JoinPoint joinPoint, Exception ex) {
    System.out.println(joinPoint.getSignature().getName() + " failed: " + ex.getMessage());
}

@After("execution(* in.strikes.aopDemo.service.StudentService.*(..))")
public void always(JoinPoint joinPoint) {
    System.out.println(joinPoint.getSignature().getName() + " is over");
}
