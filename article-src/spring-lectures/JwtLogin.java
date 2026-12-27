@Service
public class JwtService {
    private final JwtEncoder encoder;
    private final String issuer;
    private final long expiry;

    public JwtService(JwtEncoder encoder, @Value("${jwt.issuer}") String issuer, @Value("${jwt.expiry}") long expiry) {
        this.encoder = encoder; this.issuer = issuer; this.expiry = expiry;
    }

    public String generateToken(Authentication authentication) {
        Instant now = Instant.now();
        JwtClaimsSet claims = JwtClaimsSet.builder()
                .issuer(issuer)
                .subject(authentication.getName())
                .issuedAt(now)
                .expiresAt(now.plusSeconds(expiry))
                .claim("authorities", authentication.getAuthorities().stream()
                        .map(GrantedAuthority::getAuthority).toList())
                .build();
        return encoder.encode(JwtEncoderParameters.from(claims)).getTokenValue();
    }
}

@RestController
@RequestMapping("/auth")
public class AuthController {
    // authenticationManager, jwtService, constructor

    @PostMapping("/login")
    public LoginResponseDto login(@RequestBody LoginRequestDto request) {
        Authentication claim = UsernamePasswordAuthenticationToken
                .unauthenticated(request.getUsername(), request.getPassword());
        Authentication user = authenticationManager.authenticate(claim);     // exception if it does not fit
        return new LoginResponseDto(jwtService.generateToken(user));
    }
}
