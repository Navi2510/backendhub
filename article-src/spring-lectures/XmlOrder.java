package in.strikes;

public class PaymentService {                      // no annotation at all
    public void pay() {
        System.out.println("payment done");
    }
}

public class OrderService {
    private final PaymentService paymentService;

    public OrderService(PaymentService paymentService) {
        this.paymentService = paymentService;
    }
    public void placeOrder() {
        paymentService.pay();
        System.out.println("order placed");
    }
}

public class Main {
    public static void main(String[] args) {
        ApplicationContext context = new ClassPathXmlApplicationContext("beans.xml");
        OrderService order = context.getBean("orderService", OrderService.class);
        order.placeOrder();
    }
}
