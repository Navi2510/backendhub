@SpringBootApplication
public class SpringBootCoreDemoApplication {
    public static void main(String[] args) {
        ApplicationContext context =
                SpringApplication.run(SpringBootCoreDemoApplication.class, args);

        OrderService order = context.getBean(OrderService.class);   // only to show that it works
        order.placeOrder();
    }
}

@Component
class PaymentService {
    void pay() { System.out.println("payment done"); }
}

@Component
class OrderService {
    private final PaymentService paymentService;

    OrderService(PaymentService paymentService) { this.paymentService = paymentService; }

    void placeOrder() {
        paymentService.pay();
        System.out.println("order placed");
    }
}
