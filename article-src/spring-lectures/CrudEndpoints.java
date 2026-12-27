@GetMapping("/get/{id}")
public ResponseEntity<Student> getStudent(@PathVariable Long id) {
    return studentService.getStudent(id)
            .map(ResponseEntity::ok)                          // found: 200 with the student
            .orElse(ResponseEntity.notFound().build());       // not found: 404
}

@GetMapping("/getAll")
public ResponseEntity<List<Student>> getAllStudents() {
    return ResponseEntity.ok(studentService.getAllStudents());
}

@PutMapping("/update/{id}")
public ResponseEntity<Student> updateStudent(@PathVariable Long id, @RequestBody Student student) {
    return studentService.updateStudent(id, student)
            .map(ResponseEntity::ok)
            .orElse(ResponseEntity.notFound().build());
}

@DeleteMapping("/delete/{id}")
public ResponseEntity<String> deleteStudent(@PathVariable Long id) {
    if (!studentService.deleteStudent(id)) return ResponseEntity.notFound().build();
    return ResponseEntity.ok("Record deleted");
}
