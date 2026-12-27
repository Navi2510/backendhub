import java.lang.reflect.*;
import java.util.*;

public class TxProxy {
    static Map<String, Integer> database = new TreeMap<>(Map.of("A", 15000, "B", 5000));

    interface TransferService { void transfer(String from, String to, int amount, boolean crash); }

    static class TransferServiceImpl implements TransferService {
        public void transfer(String from, String to, int amount, boolean crash) {
            database.merge(from, -amount, Integer::sum);
            if (crash) throw new RuntimeException("power failure");
            database.merge(to, amount, Integer::sum);
        }
    }

    static TransferService transactional(TransferService target) {          // what @Transactional does
        return (TransferService) Proxy.newProxyInstance(TxProxy.class.getClassLoader(),
                new Class[]{TransferService.class}, (p, method, args) -> {
                    Map<String, Integer> before = new TreeMap<>(database);  // BEGIN
                    try {
                        Object result = method.invoke(target, args);
                        System.out.println("  COMMIT");
                        return result;
                    } catch (InvocationTargetException e) {
                        database = before;                                  // ROLLBACK
                        System.out.println("  ROLLBACK: " + e.getCause().getMessage());
                        throw e.getCause();
                    }
                });
    }

    static void call(TransferService service, boolean crash) {
        try { service.transfer("A", "B", 1000, crash); } catch (RuntimeException e) { }
        System.out.println(database);
    }

    public static void main(String[] args) {
        call(new TransferServiceImpl(), true);
        call(transactional(new TransferServiceImpl()), true);
        call(transactional(new TransferServiceImpl()), false);
    }
}
