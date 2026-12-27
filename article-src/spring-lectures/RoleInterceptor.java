@Component
public class AuthorizationInterceptor implements HandlerInterceptor {
    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler)
            throws IOException {
        if ("ADMIN".equals(request.getHeader("X-USER-ROLE"))) return true;

        response.setStatus(HttpServletResponse.SC_FORBIDDEN);        // 403
        response.setContentType("application/json");
        response.getWriter().write("{\"message\": \"You are not allowed to do this\"}");
        return false;                                                // the controller is not called
    }
}
