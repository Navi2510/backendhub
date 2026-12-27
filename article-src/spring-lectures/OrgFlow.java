// a sketch: the drawing shows the way, the code follows the pattern of lectures 36 to 38
http.authorizeHttpRequests(auth -> auth
        .requestMatchers("/health", "/api/auth/login").permitAll()
        .requestMatchers("/api/platform/**").hasRole("PLATFORM_ADMIN")
        .requestMatchers("/api/tenant/**").hasRole("TENANT_ADMIN")
        .requestMatchers("/api/gateway/**").hasRole("GATEWAY_SERVICE")
        .anyRequest().denyAll());

@Service
public class OrganizationService {
    // organizationRepository, constructor
    @Transactional
    public Organization create(CreateOrganizationRequest request) {
        if (organizationRepository.existsBySlug(request.slug()))                  // 1. unique?
            throw new AlreadyExistsException("slug is taken");
        return organizationRepository.save(new Organization(request.name(), request.slug()));   // 2. create
    }
}
