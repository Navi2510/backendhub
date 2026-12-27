@Component
public class ResponseBodyFilter implements Filter {
    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        var wrapped = new ContentCachingResponseWrapper((HttpServletResponse) response);
        chain.doFilter(request, wrapped);                       // 1. the controller writes into the wrapper

        String original = new String(wrapped.getContentAsByteArray(), StandardCharsets.UTF_8);   // 2.
        String changed = """
                { "data": %s, "appName": "Student Management System" }
                """.formatted(original);                        // 3.

        wrapped.resetBuffer();                                  // 4. throw the old text away
        wrapped.getOutputStream().write(changed.getBytes(StandardCharsets.UTF_8));
        wrapped.copyBodyToResponse();                           // 5. only now it goes to the client
    }
}
