@Component
public class CartService implements BeanNameAware {
    private final Map<Integer, String> items = new HashMap<>();

    public CartService() {
        System.out.println("1. constructor");
    }

    @Override
    public void setBeanName(String name) {         // Spring calls it
        System.out.println("2. my name is " + name);
    }

    @PostConstruct
    public void start() {                          // Spring calls it
        items.put(1, "Aditya");
        items.put(2, "Rohit");
        System.out.println("3. bean is ready");
    }

    public String getValue(int key) {              // you call it
        return items.get(key);
    }

    @PreDestroy
    public void stop() {                           // Spring calls it
        items.clear();
        System.out.println("5. bean is going to be destroyed");
    }
}

public class Main {
    public static void main(String[] args) {
        ConfigurableApplicationContext context =
                new AnnotationConfigApplicationContext(AppConfig.class);
        CartService cart = context.getBean(CartService.class);
        System.out.println("4. " + cart.getValue(1));
        context.close();
    }
}
