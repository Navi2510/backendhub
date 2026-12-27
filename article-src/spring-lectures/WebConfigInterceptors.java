@Configuration
public class WebConfig implements WebMvcConfigurer {
    private final AuthenticationInterceptor authentication;
    private final AuthorizationInterceptor authorization;
    private final LoggingInterceptor logging;
    // constructor with all three

    @Override
    public void addInterceptors(InterceptorRegistry registry) {      // with s: addInterceptors
        registry.addInterceptor(authentication)
                .addPathPatterns("/api/**")
                .excludePathPatterns("/api/login", "/api/public/**")
                .order(1);
        registry.addInterceptor(authorization).addPathPatterns("/api/admin/**").order(2);
        registry.addInterceptor(logging).order(3);
    }
}
