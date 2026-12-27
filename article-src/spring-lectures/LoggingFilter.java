@Component
@Order(2)
public class LoggingFilter implements Filter {                      // jakarta.servlet.Filter

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        HttpServletRequest httpRequest = (HttpServletRequest) request;
        HttpServletResponse httpResponse = (HttpServletResponse) response;

        String requestId = UUID.randomUUID().toString();
        httpResponse.setHeader("X-Request-Id", requestId);           // before the chain!
        System.out.println(requestId + " " + httpRequest.getMethod() + " " + httpRequest.getRequestURI());

        long start = System.currentTimeMillis();
        try {
            chain.doFilter(request, response);                       // go on
        } finally {                                                  // also after an exception
            long duration = System.currentTimeMillis() - start;
            System.out.println(requestId + " status " + httpResponse.getStatus() + ", " + duration + " ms");
        }
    }
}
