public class DummyFilter implements Filter { /* ... no @Component! */ }

@Configuration
public class FilterConfig {
    @Bean
    public FilterRegistrationBean<DummyFilter> dummyFilter() {
        FilterRegistrationBean<DummyFilter> registration = new FilterRegistrationBean<>();
        registration.setFilter(new DummyFilter());
        registration.addUrlPatterns("/api/*", "/admin/*");      // only for these URLs
        registration.setOrder(1);
        registration.setName("dummyFilter");
        return registration;
    }
}
