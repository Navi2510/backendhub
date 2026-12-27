public class DiamondFixed {
    public static void main(String[] args) {
        new D().fun();
    }
}

interface B { default void fun() { System.out.println("fun of B"); } }
interface C { default void fun() { System.out.println("fun of C"); } }

class D implements B, C {
    @Override
    public void fun() {
        B.super.fun();                       // B's version
        C.super.fun();                       // C's version
        System.out.println("fun of D");
    }
}
