public class InnerDemo {
    public static void main(String[] args) {
        Outer outer = new Outer();
        Outer.Inner inner = outer.new Inner();
        inner.fun();
    }
}

class Outer {
    private int x = 10;

    class Inner {
        int x = 20;

        void fun() {
            System.out.println(x);               // its own
            System.out.println(Outer.this.x);    // the outer object's
        }
    }
}
