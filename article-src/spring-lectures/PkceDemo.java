import java.nio.charset.StandardCharsets;
import java.security.*;
import java.util.*;

public class PkceDemo {
    static Map<String, String> challenges = new HashMap<>();              // what Google has noted: code -> challenge

    static String challenge(String verifier) throws Exception {
        byte[] hash = MessageDigest.getInstance("SHA-256").digest(verifier.getBytes(StandardCharsets.US_ASCII));
        return Base64.getUrlEncoder().withoutPadding().encodeToString(hash);
    }

    static String tokenEndpoint(String code, String verifier) throws Exception {
        boolean fits = challenge(verifier).equals(challenges.get(code));
        return fits ? "here is your access token" : "rejected";
    }

    public static void main(String[] args) throws Exception {
        byte[] random = new byte[32];
        new SecureRandom().nextBytes(random);
        String verifier = Base64.getUrlEncoder().withoutPadding().encodeToString(random);   // stays with our server

        challenges.put("CODE-42", challenge(verifier));                    // 1. only the challenge travels
        System.out.println("thief:      " + tokenEndpoint("CODE-42", "some guess"));        // he has only the code
        System.out.println("our server: " + tokenEndpoint("CODE-42", verifier));
    }
}
