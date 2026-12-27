public Student createStudent(Student student) {
    log.info("StudentService.createStudent started");           // logging
    securityService.checkPermission("CREATE_STUDENT");          // security
    long start = System.currentTimeMillis();                    // time
    try {
        Student result = studentRepository.save(student);       // <- the real work
        auditService.record("STUDENT_CREATED");                 // audit
        return result;
    } catch (Exception e) {
        log.error("createStudent failed", e);                   // logging
        throw e;
    } finally {
        metrics.record(System.currentTimeMillis() - start);     // time
    }
}
