@Entity
public class AppUser {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;
    private String email;
    private String provider;               // "google"
    private String providerSubject;        // the id of the user at Google
    private String role;                   // no password anywhere!
}

public interface AppUserRepository extends JpaRepository<AppUser, Long> {
    Optional<AppUser> findByProviderAndProviderSubject(String provider, String providerSubject);
}

@Service
public class AppUserService {
    // appUserRepository, constructor
    @Transactional
    public AppUser registerOrUpdate(String provider, OidcUser google) {
        AppUser user = appUserRepository
                .findByProviderAndProviderSubject(provider, google.getSubject())
                .orElseGet(() -> new AppUser(provider, google.getSubject(), "USER"));     // first visit
        user.setName(google.getFullName());
        user.setEmail(google.getEmail());
        return appUserRepository.save(user);
    }
}
