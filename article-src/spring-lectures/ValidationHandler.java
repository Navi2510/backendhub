@ExceptionHandler(MethodArgumentNotValidException.class)       // thrown because of @Valid
public ResponseEntity<ValidationErrorResponseDto> handleValidation(
        MethodArgumentNotValidException ex, HttpServletRequest request) {

    Map<String, String> fieldErrors = new HashMap<>();
    ex.getBindingResult().getFieldErrors()
            .forEach(error -> fieldErrors.put(error.getField(), error.getDefaultMessage()));

    ValidationErrorResponseDto body = new ValidationErrorResponseDto(LocalDateTime.now(), 400,
            "Bad Request", "Validation failed", request.getRequestURI(), fieldErrors);
    return ResponseEntity.badRequest().body(body);
}
