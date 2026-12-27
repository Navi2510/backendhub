public class NoOverride {
    public static void main(String[] args) {
        A a = new B();
        a.show();                        // normal method: the object decides
        a.fun();                         // static method: the reference decides
        System.out.println(a.x);         // variable: the reference decides
    }
}

class A {
    int x = 10;
    void show() { System.out.println("show of A"); }
    static void fun() { System.out.println("fun of A"); }
}

class B extends A {
    int x = 20;
    void show() { System.out.println("show of B"); }
    static void fun() { System.out.println("fun of B"); }
}
