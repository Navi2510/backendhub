@Transactional
public void saveAll(List<Student> students) {
    for (int i = 0; i < students.size(); i++) {
        entityManager.persist(students.get(i));
        if ((i + 1) % 100 == 0) {
            entityManager.flush();                 // send these hundred
            entityManager.clear();                 // and forget them, so that the memory stays free
        }
    }
}
