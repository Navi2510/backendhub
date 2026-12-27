public class TightOrder {
    static class EmailService {
        void sendNotification() { System.out.println("email notification sent"); }
    }

    static class OrderService {
        private final EmailService notification = new EmailService();   // makes it itself

        void placeOrder() {
            System.out.println("order placed");
            notification.sendNotification();
        }
    }

    public static void main(String[] args) {
        new OrderService().placeOrder();
    }
}
