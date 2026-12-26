import java.util.*;

class Solution {
    public boolean isMatch(String s, String p) {
        return f(p.length(), s.length(), p, s);
    }

    // f(i, j) = pattern ke pehle i chars, string ke pehle j chars ko match karte?
    private boolean f(int i, int j, String p, String s) {
        // Step 1: base cases
        if (i == 0 && j == 0) return true;   // dono khatam
        if (i == 0) return false;            // pattern khatam, string baaki
        if (j == 0) {                        // string khatam → bacha pattern sirf '*' ho
            for (int k = 0; k < i; k++)
                if (p.charAt(k) != '*') return false;
            return true;
        }

        // Step 2: same char ya '?' → dono aage
        if (p.charAt(i - 1) == s.charAt(j - 1) || p.charAt(i - 1) == '?') return f(i - 1, j - 1, p, s);

        // Step 3: '*' → khaali (pattern aage) ya ek char kha lo (string aage)
        if (p.charAt(i - 1) == '*') return f(i - 1, j, p, s) || f(i, j - 1, p, s);
        return false;
    }
}
