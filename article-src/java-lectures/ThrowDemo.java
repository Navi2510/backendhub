public class ThrowDemo {
    static void checkEligibility(int age) {
        if (age < 0) {
            throw new IllegalArgumentException("Age cannot be negative");
        }
        System.out.println(age >= 18 ? "You may vote" : "Too young");
    }

    public static void main(String[] args) {
        checkEligibility(29);
        try {
            checkEligibility(-5);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        System.out.println("the program goes on");
    }
}
