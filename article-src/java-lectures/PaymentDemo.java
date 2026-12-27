public class PaymentDemo {
    public static void main(String[] args) {
        Payment p = new CreditCard();
        p.pay();
        p = new DebitCard();
        p.pay();
    }
}

interface Payment {
    void pay();
}

class CreditCard implements Payment {
    @Override
    public void pay() { System.out.println("Paying with a credit card"); }
}

class DebitCard implements Payment {
    @Override
    public void pay() { System.out.println("Paying with a debit card"); }
}
