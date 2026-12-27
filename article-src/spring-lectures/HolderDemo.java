public class HolderDemo {
    static final ThreadLocal<String> holder = new ThreadLocal<>();      // like SecurityContextHolder

    static void controller() { service(); }                             // passes nothing on
    static void service() {
        System.out.println(Thread.currentThread().getName() + " works for " + holder.get());
    }

    public static void main(String[] args) throws InterruptedException {
        for (String user : new String[]{"Adity", "Rohit"}) {
            Thread request = new Thread(() -> {
                holder.set(user);                                       // the filter has checked the user
                try { controller(); } finally { holder.remove(); }      // clean up at the end
            }, "request of " + user);
            request.start();
            request.join();
        }
        System.out.println("main sees " + holder.get());
    }
}
