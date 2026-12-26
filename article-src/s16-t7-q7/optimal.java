import java.util.*;

class Solution {
    public int findNumberOfLIS(int[] nums) {
        int n = nums.length;
        int[] dp = new int[n];
        int[] cnt = new int[n];
        int maxi = 0;

        // Step 1: dp[i] = i pe khatam LIS length, cnt[i] = aisi kitni
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            cnt[i] = 1;
            for (int prev = 0; prev < i; prev++) {
                if (nums[prev] < nums[i]) {
                    if (1 + dp[prev] > dp[i]) {   // nayi lambi length → count inherit
                        dp[i] = 1 + dp[prev];
                        cnt[i] = cnt[prev];
                    } else if (1 + dp[prev] == dp[i]) {   // same length ka aur raasta → count jodo
                        cnt[i] += cnt[prev];
                    }
                }
            }
            maxi = Math.max(maxi, dp[i]);
        }

        // Step 2: jin i pe dp == maxi, unke counts ka sum
        int total = 0;
        for (int i = 0; i < n; i++)
            if (dp[i] == maxi) total += cnt[i];
        return total;
    }
}
