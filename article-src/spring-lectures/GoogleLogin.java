@Service
public class CustomOidcUserService implements OAuth2UserService<OidcUserRequest, OidcUser> {
    private final OidcUserService delegate = new OidcUserService();       // the one from Spring
    private final AppUserService appUserService;
    public CustomOidcUserService(AppUserService appUserService) { this.appUserService = appUserService; }

    @Override
    public OidcUser loadUser(OidcUserRequest request) {
        OidcUser user = delegate.loadUser(request);                       // Spring does its work
        appUserService.registerOrUpdate(request.getClientRegistration().getRegistrationId(), user);   // we add ours
        return user;
    }
}

@Configuration
public class SecurityConfig {
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http, CustomOidcUserService users) throws Exception {
        http.authorizeHttpRequests(auth -> auth
                .requestMatchers("/").permitAll()
                .anyRequest().authenticated())
            .oauth2Login(oauth -> oauth
                .userInfoEndpoint(info -> info.oidcUserService(users))
                .defaultSuccessUrl("/profile", true));
        return http.build();
    }
}

@GetMapping("/profile")
public Map<String, Object> profile(@AuthenticationPrincipal OidcUser user) {
    return Map.of("name", user.getFullName(), "email", user.getEmail(), "subject", user.getSubject());
}
