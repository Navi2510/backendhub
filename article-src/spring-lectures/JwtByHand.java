import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.util.Base64;

public class JwtByHand {
    static final byte[] SECRET = "only-the-server-knows-this-secret".getBytes(StandardCharsets.UTF_8);

    static String encode(byte[] b) { return Base64.getUrlEncoder().withoutPadding().encodeToString(b); }
    static String encode(String s) { return encode(s.getBytes(StandardCharsets.UTF_8)); }
    static String decode(String s) { return new String(Base64.getUrlDecoder().decode(s), StandardCharsets.UTF_8); }

    static String sign(String input) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(SECRET, "HmacSHA256"));
        return encode(mac.doFinal(input.getBytes(StandardCharsets.UTF_8)));
    }

    static boolean valid(String token) throws Exception {
        String[] p = token.split("\\.");
        return sign(p[0] + "." + p[1]).equals(p[2]);              // calculate again and compare
    }

    public static void main(String[] args) throws Exception {
        String header = encode("{\"alg\":\"HS256\",\"typ\":\"JWT\"}");
        String payload = encode("{\"sub\":\"aditya\",\"role\":\"USER\"}");
        String token = header + "." + payload + "." + sign(header + "." + payload);
        System.out.println(token);
        System.out.println("anyone can read:  " + decode(token.split("\\.")[1]));
        System.out.println("valid?            " + valid(token));

        String evil = header + "." + encode("{\"sub\":\"aditya\",\"role\":\"ADMIN\"}") + "." + token.split("\\.")[2];
        System.out.println("after the change: " + decode(evil.split("\\.")[1]));
        System.out.println("valid?            " + valid(evil));
    }
}
