public class TooEarly {
    static class PriceList { int priceOf(String item) { return 40; } }

    static class CartService {
        PriceList prices;                       // comes later, as with a setter or a field

        CartService() {
            System.out.println("in the constructor: prices = " + prices);
        }
        void ready() {                          // like a method with @PostConstruct
            System.out.println("in ready(): pen costs " + prices.priceOf("pen"));
        }
    }

    public static void main(String[] args) {    // this time we play Spring ourselves
        CartService cart = new CartService();   // 1. create
        cart.prices = new PriceList();          // 2. inject
        cart.ready();                           // 3. initialise
    }
}
