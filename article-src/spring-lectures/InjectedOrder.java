public class InjectedOrder {
    interface NotificationService { void sendNotification(); }

    static class EmailService implements NotificationService {
        public void sendNotification() { System.out.println("email notification sent"); }
    }
    static class SmsService implements NotificationService {
        public void sendNotification() { System.out.println("SMS notification sent"); }
    }
    static class FakeEmailService implements NotificationService {      // only for tests
        public void sendNotification() { System.out.println("nothing really sent"); }
    }

    static class OrderService {
        private final NotificationService notification;

        OrderService(NotificationService notification) {                // gets it from outside
            this.notification = notification;
        }
        void placeOrder() {
            System.out.println("order placed");
            notification.sendNotification();
        }
    }

    public static void main(String[] args) {
        new OrderService(new EmailService()).placeOrder();
        new OrderService(new SmsService()).placeOrder();
        new OrderService(new FakeEmailService()).placeOrder();
    }
}
