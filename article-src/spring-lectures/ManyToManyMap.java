@Entity
public class Student {
    // id, name
    @ManyToMany
    @JoinTable(name = "student_course",
            joinColumns = @JoinColumn(name = "student_id"),            // to me
            inverseJoinColumns = @JoinColumn(name = "course_id"))      // to the other side
    private Set<Course> courses = new HashSet<>();

    public void addCourse(Course course) {
        courses.add(course);
        course.getStudents().add(this);
    }
}

@Entity
public class Course {
    // id, name
    @ManyToMany(mappedBy = "courses")
    private Set<Student> students = new HashSet<>();
}
