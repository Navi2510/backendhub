@Transactional
public void createStudent(Student student, Long departmentId) {
    Department department = departmentRepository.findById(departmentId);
    if (department == null) throw new ResourceNotFoundException("no department " + departmentId);

    department.addStudent(student);
    studentRepository.save(student);             // INSERT INTO student (name, department_id) VALUES (?, ?)
}
