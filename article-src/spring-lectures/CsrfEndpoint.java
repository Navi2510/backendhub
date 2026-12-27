@GetMapping("/csrf")
public CsrfToken csrf(CsrfToken token) {      // Spring passes the token in
    return token;                             // send it back as the header X-CSRF-TOKEN
}
