@Component
public class LoggingInterceptor implements HandlerInterceptor {

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        request.setAttribute("start", System.nanoTime());            // not in a field of this class!
        System.out.println(request.getMethod() + " " + request.getRequestURI());

        if (handler instanceof HandlerMethod method)                 // this is what a filter cannot do
            System.out.println("-> " + method.getBeanType().getSimpleName()
                    + "." + method.getMethod().getName() + "()");
        return true;                                                 // go on
    }

    @Override
    public void afterCompletion(HttpServletRequest request, HttpServletResponse response,
                                Object handler, Exception ex) {
        long ms = (System.nanoTime() - (Long) request.getAttribute("start")) / 1_000_000;
        System.out.println("status " + response.getStatus() + ", " + ms + " ms");
    }
}
