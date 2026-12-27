Authentication authentication = SecurityContextHolder.getContext().getAuthentication();

authentication.getName();              // "aditya"
authentication.getPrincipal();         // the UserDetails object
authentication.getAuthorities();       // [ROLE_USER]
authentication.isAuthenticated();      // true
