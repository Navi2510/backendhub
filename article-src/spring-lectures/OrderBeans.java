@Component
public class PaymentService {
    public void pay() {
        System.out.println("payment done");
    }
}

@Component
public class OrderService {
    private final PaymentService paymentService;

    public OrderService(PaymentService paymentService) {      // Spring hands it in
        this.paymentService = paymentService;
    }

    public void placeOrder() {
        paymentService.pay();
        System.out.println("order placed");
    }
}

@Configuration                                 // here are the rules
@ComponentScan("in.coderarmy")                 // look here for @Component
public class AppConfig { }

public class Main {
    public static void main(String[] args) {
        ApplicationContext context = new AnnotationConfigApplicationContext(AppConfig.class);
        OrderService order = context.getBean(OrderService.class);      // no new!
        order.placeOrder();
    }
}
