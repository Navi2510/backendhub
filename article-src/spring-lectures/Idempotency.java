import java.util.*;

public class Idempotency {
    record Saved(String body, String status, String response) { }
    static Map<String, Saved> redis = new HashMap<>();
    static int orders = 0;

    static String post(String key, String body) {
        Saved saved = redis.get(key);
        if (saved != null) {
            if (!saved.body().equals(body)) return "409, same key but another order";
            if (saved.status().equals("PROCESSING")) return "409, still working on it";
            return saved.response() + "  (from Redis)";
        }
        redis.put(key, new Saved(body, "PROCESSING", null));            // reserve first
        String response = "201, order " + (++orders) + ": " + body;     // the real call to FoodFast
        redis.put(key, new Saved(body, "DONE", response));
        return response;
    }

    public static void main(String[] args) {
        System.out.println(post("abc123", "burger"));
        System.out.println(post("abc123", "burger"));                   // clicked twice
        System.out.println(post("abc123", "pizza"));
        System.out.println(post("xyz789", "burger"));                   // a new order
        System.out.println("orders stored: " + orders);
    }
}
