import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;
import java.security.*;
import java.util.*;

public class SaltDemo {
    static byte[] hash(String password, byte[] salt) throws Exception {      // slow on purpose: 100 000 rounds
        return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
                .generateSecret(new PBEKeySpec(password.toCharArray(), salt, 100_000, 256)).getEncoded();
    }

    static String encode(String password) throws Exception {
        byte[] salt = new byte[16];
        new SecureRandom().nextBytes(salt);                                  // new for each user
        Base64.Encoder b = Base64.getEncoder();
        return b.encodeToString(salt) + "$" + b.encodeToString(hash(password, salt));
    }

    static boolean matches(String password, String stored) throws Exception {
        String[] parts = stored.split("\\$");
        byte[] salt = Base64.getDecoder().decode(parts[0]);                  // the salt stands in front
        return MessageDigest.isEqual(hash(password, salt), Base64.getDecoder().decode(parts[1]));
    }

    public static void main(String[] args) throws Exception {
        String adity = encode("secret123");
        String rohit = encode("secret123");
        System.out.println("same password, same hash?  " + adity.equals(rohit));
        System.out.println("secret123 matches adity:   " + matches("secret123", adity));
        System.out.println("secret123 matches rohit:   " + matches("secret123", rohit));
        System.out.println("secret124 matches adity:   " + matches("secret124", adity));
    }
}
