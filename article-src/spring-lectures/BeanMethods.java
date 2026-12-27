@Configuration
@ComponentScan
public class AppConfig {

    @Bean                                      // a class with values Spring cannot know
    public User user() {
        return new User("Aditya", 28);
    }

    @Bean                                      // a class from a foreign JAR
    public CartService cartService() {
        return new CartService();
    }

    @Bean
    public PaymentService cardPayment() {
        return new CardPayment();
    }

    @Bean                                      // Spring fills in the parameter
    public OrderService orderService(PaymentService paymentService) {
        return new OrderService(paymentService);
    }
}
