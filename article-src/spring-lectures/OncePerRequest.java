@Component
public class ApiLoggingFilter extends OncePerRequestFilter {      // a class of Spring

    @Override
    protected boolean shouldNotFilter(HttpServletRequest request) {
        return !request.getRequestURI().startsWith("/api/");      // true = skip me
    }

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response,
                                    FilterChain chain) throws ServletException, IOException {
        System.out.println(request.getMethod() + " " + request.getRequestURI());   // no cast
        chain.doFilter(request, response);
    }
}
