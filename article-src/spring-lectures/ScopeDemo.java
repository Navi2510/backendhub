@Component
@Scope("prototype")                            // without this line: singleton
public class OrderService {
    public OrderService() {
        System.out.println("order service created");
    }
}

public class Main {
    public static void main(String[] args) {
        ApplicationContext context = new AnnotationConfigApplicationContext(AppConfig.class);
        OrderService one = context.getBean(OrderService.class);
        OrderService two = context.getBean(OrderService.class);
        System.out.println(one == two);
    }
}
