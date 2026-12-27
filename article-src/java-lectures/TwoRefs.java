public class TwoRefs {
    static class Student {
        String name;
        int age;
        Student() { System.out.println("a new object, name = " + name + ", age = " + age); }
    }

    public static void main(String[] args) {
        Student s1 = new Student();
        s1.name = "Aditya";
        Student s2 = s1;                 // no new object
        s2.age = 28;
        System.out.println(s1.name + " " + s1.age);

        s1 = null;                       // s2 still holds the object
        System.out.println(s2.name);
        s2 = null;                       // now nobody does: ready for garbage collection
    }
}
