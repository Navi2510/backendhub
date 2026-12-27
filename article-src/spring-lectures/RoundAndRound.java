public class RoundAndRound {
    static int count = 0;

    static class A {
        B b;
        A() { if (count++ < 2) System.out.println("A created"); this.b = new B(); }
    }
    static class B {
        A a;
        B() { if (count++ < 2) System.out.println("B created"); this.a = new A(); }
    }

    public static void main(String[] args) {
        try {
            new A();
        } catch (StackOverflowError e) {
            System.out.println("... and so on, then: " + e.getClass().getSimpleName());
        }
    }
}
