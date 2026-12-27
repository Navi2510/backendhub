public Page<Student> getStudents(int page, int size) {
    Pageable pageable = PageRequest.of(page, size, Sort.by("name").ascending().and(Sort.by("age").descending()));
    return studentRepository.findAll(pageable);
}

Page<Student> result = studentService.getStudents(0, 10);        // the first page is number 0
result.getContent();            // List<Student>, at most 10
result.getTotalElements();      // how many there are altogether
result.getTotalPages();
result.hasNext();
