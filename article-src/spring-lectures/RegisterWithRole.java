Role role = roleRepository.findByName("ROLE_USER")
        .orElseThrow(() -> new IllegalStateException("ROLE_USER is missing in the table"));
user.getRoles().add(role);                                    // the server decides, not the client
userRepository.save(user);

// and in the UserRepository: load the roles together with the user
@EntityGraph(attributePaths = "roles")
Optional<User> findByUsername(String username);
