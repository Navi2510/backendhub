@Component
public class DemoRunner implements ApplicationRunner {
    private final PaymentGateway paymentGateway;

    public DemoRunner(PaymentGateway paymentGateway) {
        this.paymentGateway = paymentGateway;
    }

    @Override
    public void run(ApplicationArguments args) {      // Spring Boot calls it after the start
        paymentGateway.print();
    }
}

@SpringBootApplication
public class DemoApplication {
    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);      // nothing else
    }
}
