import java.util.*;

class Solution {
    public int minCut(String s) {
        int n = s.length();
        int[] dp = new int[n + 1];   // dp[n] = 0

        // Step 1: i peeche se
        for (int i = n - 1; i >= 0; i--) {
            int mini = Integer.MAX_VALUE;
            for (int j = i; j < n; j++) {
                if (isPal(i, j, s)) mini = Math.min(mini, 1 + dp[j + 1]);
            }
            dp[i] = mini;
        }
        return dp[0] - 1;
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
