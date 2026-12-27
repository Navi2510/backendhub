@Bean
public SecretKey jwtSecretKey(@Value("${jwt.secret}") String secret) {
    return new SecretKeySpec(Base64.getDecoder().decode(secret), "HmacSHA256");
}

@Bean
public JwtEncoder jwtEncoder(SecretKey key) {                              // makes and signs tokens
    return NimbusJwtEncoder.withSecretKey(key).algorithm(MacAlgorithm.HS256).build();
}

@Bean
public JwtDecoder jwtDecoder(SecretKey key, @Value("${jwt.issuer}") String issuer) {    // checks them
    NimbusJwtDecoder decoder = NimbusJwtDecoder.withSecretKey(key).macAlgorithm(MacAlgorithm.HS256).build();
    decoder.setJwtValidator(JwtValidators.createDefaultWithIssuer(issuer));             // expiry and issuer
    return decoder;
}

@Bean
public AuthenticationManager authenticationManager(DaoAuthenticationProvider provider) {
    return new ProviderManager(provider);
}
