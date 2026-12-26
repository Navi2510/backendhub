import java.util.*;

class Solution {
    public int minCut(String s) {
        int n = s.length();
        int[] dp = new int[n];
        Arrays.fill(dp, -1);
        return f(0, s, dp) - 1;
    }

    private int f(int i, String s, int[] dp) {
        if (i == s.length()) return 0;

        if (dp[i] != -1) return dp[i];   // Step 1: pehle se pata

        // Step 2: pehla palindrome try, min store
        int mini = Integer.MAX_VALUE;
        for (int j = i; j < s.length(); j++) {
            if (isPal(i, j, s)) mini = Math.min(mini, 1 + f(j + 1, s, dp));
        }
        return dp[i] = mini;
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
