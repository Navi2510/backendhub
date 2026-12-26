class Student {
    String name;
}

public class Main {
    public static void main(String[] args) {
        Student s1 = new Student();   // object heap me, s1 stack me
        s1.name = "Ravi";
        Student s2 = s1;              // sirf address copy hua
        s2.name = "Aman";             // same object change hua
        System.out.println(s1.name);
        System.out.println(s1 == s2); // dono me same address hai
    }
}
