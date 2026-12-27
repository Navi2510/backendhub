public class BankDemo {
    public static void main(String[] args) {
        BankAccount ba = new BankAccount();
        ba.deposit(500);
        ba.withdraw(300);
        ba.withdraw(1000);
        System.out.println(ba.getBalance());
    }
}

class BankAccount {
    private double balance;                  // nobody outside can touch it

    public void deposit(double amount) {
        if (amount <= 0) {
            System.out.println("Amount must be more than 0");
            return;
        }
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount <= 0 || amount > balance) {
            System.out.println("Cannot withdraw " + amount);
            return;
        }
        balance -= amount;
    }

    public double getBalance() {
        return balance;
    }
}
