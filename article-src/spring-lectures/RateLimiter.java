import java.util.*;

public class RateLimiter {
    record Entry(int count, long expiresAt) { }
    static Map<String, Entry> redis = new HashMap<>();              // stands for Redis

    static String request(String key, long now, int limit) {
        Entry e = redis.get(key);
        e = (e == null || now >= e.expiresAt()) ? new Entry(1, now + 60) : new Entry(e.count() + 1, e.expiresAt());
        redis.put(key, e);
        return e.count() <= limit ? "ok (" + e.count() + ")" : "429, try again in " + (e.expiresAt() - now) + " s";
    }

    public static void main(String[] args) {
        for (int second : new int[]{1, 5, 45, 50, 55, 59, 61})
            System.out.println("second " + second + ": " + request("gateway:route:101:orders:1.2.3.4", second, 5));
    }
}
