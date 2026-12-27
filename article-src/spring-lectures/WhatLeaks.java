public class WhatLeaks {
    record Student(long id, String name, String password, boolean deleted) { }     // entity
    record StudentResponseDto(long id, String name) { }                            // for outside

    static StudentResponseDto mapToDto(Student s) { return new StudentResponseDto(s.id(), s.name()); }

    public static void main(String[] args) {
        Student fromDatabase = new Student(1, "Aditya", "x9$kL", false);
        System.out.println("entity: " + fromDatabase);
        System.out.println("dto:    " + mapToDto(fromDatabase));
    }
}
