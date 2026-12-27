public class StaticNested {
    public static void main(String[] args) {
        Outer.Inner in = new Outer.Inner();     // no Outer object needed
        in.fun(new Outer());

        System.out.println(new BankAccount().computeInterest(1000));
    }
}

class Outer {
    private static int x = 4;
    private int y = 7;

    static class Inner {
        void fun(Outer o) {
            System.out.println(x);              // static: directly
            System.out.println(o.y);            // non-static: through an object
        }
    }
}

class BankAccount {
    public double computeInterest(double principal) {
        return InterestCalculator.yearly(principal, 0.09);
    }

    private static class InterestCalculator {   // a hidden helper
        static double yearly(double principal, double rate) {
            return principal * rate;
        }
    }
}
