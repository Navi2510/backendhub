public class CreateStudentRequestDto {
    @NotBlank(message = "Student name is required")
    @Size(min = 2, max = 50, message = "Name must be between 2 and 50 characters")
    private String name;

    @NotNull(message = "Age is required")
    @Min(value = 18, message = "Student must be at least 18 years old")
    private Integer age;                                   // Integer, so that null can be noticed

    @NotBlank(message = "Email is required")
    @Email(message = "Email must be valid")
    private String email;

    @NotNull(message = "Roll number is required")
    private Integer rollNumber;
}

// in the controller
@PostMapping("/create")
public ResponseEntity<StudentResponseDto> createStudent(
        @Valid @RequestBody CreateStudentRequestDto request) {      // without @Valid nothing is checked
    return ResponseEntity.status(HttpStatus.CREATED).body(studentService.createStudent(request));
}
