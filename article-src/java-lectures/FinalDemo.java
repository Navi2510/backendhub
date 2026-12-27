public class FinalDemo {
    static final double PI = 3.14;       // one for all, never changes

    public static void main(String[] args) {
        System.out.println(PI);

        final int x;
        x = 4;                           // first value, allowed
        System.out.println(x);

        Account a = new Account(501);
        System.out.println(a.id);
    }
}

class Account {
    final int id;                        // each account has its own

    Account(int id) {
        this.id = id;                    // given once, in the constructor
    }
}
