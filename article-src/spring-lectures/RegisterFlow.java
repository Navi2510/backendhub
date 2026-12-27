@Configuration
public class SecurityConfig {
    @Bean
    public PasswordEncoder passwordEncoder() { return new BCryptPasswordEncoder(); }
}

@Service
public class AuthService {
    // userRepository, passwordEncoder, constructor

    public RegisterResponseDto register(RegisterRequestDto request) {
        if (userRepository.existsByUsername(request.getUsername()))
            throw new UserAlreadyExistsException("username is taken");

        User user = new User();
        user.setUsername(request.getUsername());
        user.setPassword(passwordEncoder.encode(request.getPassword()));      // the most important line
        userRepository.save(user);
        return new RegisterResponseDto(user.getUsername(), "user saved");     // no password in the answer
    }
}

@RestController
@RequestMapping("/api/users")
public class UserController {
    // authService, constructor
    @PostMapping("/register")
    public ResponseEntity<RegisterResponseDto> register(@Valid @RequestBody RegisterRequestDto request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(authService.register(request));
    }
}
