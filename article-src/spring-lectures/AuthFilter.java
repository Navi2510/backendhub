@Component
@Order(1)                                                            // first of all
public class AuthenticationFilter implements Filter {

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        String apiKey = ((HttpServletRequest) request).getHeader("X-API-KEY");
        HttpServletResponse httpResponse = (HttpServletResponse) response;

        if (!"secret123".equals(apiKey)) {
            httpResponse.setStatus(HttpServletResponse.SC_UNAUTHORIZED);        // 401
            httpResponse.setContentType("application/json");
            httpResponse.getWriter().write("{\"message\": \"Invalid or missing API key\"}");
            return;                                                  // no chain.doFilter: the end
        }
        chain.doFilter(request, response);
    }
}
