public class CreateStudentRequestDto {             // what the client may send
    private String name;
    private Integer age;
    private String email;
    private Integer rollNumber;
    private String subject;
    // getters and setters
}

public class UpdateStudentRequestDto {             // no email: it cannot be changed
    private String name;
    private Integer age;
    private Integer rollNumber;
    private String subject;
    // getters and setters
}

public class StudentResponseDto {                  // what the client gets back
    private Long id;
    private String name;
    private Integer age;
    private String email;
    private String message;
    // getters and setters
}
