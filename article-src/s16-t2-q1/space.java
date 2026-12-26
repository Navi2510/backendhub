import java.util.*;

class Solution {
    public int climbStairs(int n) {
        // Step 1: sirf do pichhli values chahiye: prev2 = dp[i-2], prev = dp[i-1]
        int prev2 = 1, prev = 1;

        // Step 2: har i pe cur banao, phir dono aage khiskao
        for (int i = 2; i <= n; i++) {
            int cur = prev + prev2;
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
}
