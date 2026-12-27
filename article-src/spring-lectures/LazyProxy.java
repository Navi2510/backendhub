@Lazy
@Component
public class PaymentService {
    public PaymentService() { System.out.println("payment service created"); }
    public void pay()       { System.out.println("payment successful"); }
}

@Component
public class OrderService {
    private final PaymentService paymentService;

    public OrderService(@Lazy PaymentService paymentService) {      // gets a stand-in
        this.paymentService = paymentService;
        System.out.println("order service created");
    }

    public void placeOrder() {
        paymentService.pay();                                      // only now the real one is made
        System.out.println("order placed");
    }
}
