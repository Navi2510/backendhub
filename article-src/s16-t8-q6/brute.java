import java.util.*;

class Solution {
    public int minCut(String s) {
        return f(0, s) - 1;   // f partitions ginta, cuts = partitions - 1
    }

    // f(i) = s[i..] ko palindromes me todne ke min partitions (front partition)
    private int f(int i, String s) {
        if (i == s.length()) return 0;   // Step 1: kuch nahi bacha

        // Step 2: pehla palindrome s[i..j], baaki f(j + 1)
        int mini = Integer.MAX_VALUE;
        for (int j = i; j < s.length(); j++) {
            if (isPal(i, j, s)) mini = Math.min(mini, 1 + f(j + 1, s));
        }
        return mini;
    }

    private boolean isPal(int i, int j, String s) {
        while (i < j) {
            if (s.charAt(i) != s.charAt(j)) return false;
            i++;
            j--;
        }
        return true;
    }
}
