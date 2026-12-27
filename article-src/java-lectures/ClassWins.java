public class ClassWins {
    public static void main(String[] args) {
        new C().fun();
    }
}

interface A { default void fun() { System.out.println("from the interface"); } }

class B { public void fun() { System.out.println("from the class"); } }

class C extends B implements A { }
