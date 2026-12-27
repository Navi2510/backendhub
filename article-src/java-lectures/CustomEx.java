public class CustomEx {
    static class InvalidAgeException extends Exception {
        private final int age;

        InvalidAgeException(String message, int age) {
            super(message);
            this.age = age;
        }

        int getAge() { return age; }
    }

    static void checkAge(int age) throws InvalidAgeException {
        if (age < 0) throw new InvalidAgeException("Age cannot be negative", age);
        System.out.println("ok");
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(-5);
        } catch (InvalidAgeException e) {
            System.out.println(e.getMessage() + ", entered: " + e.getAge());
        }
    }
}
