import java.util.*;

class Solution {
    public List<Integer> printLIS(int[] nums) {
        int n = nums.length;
        int[] dp = new int[n], parent = new int[n];
        int last = 0;

        // Step 1: dp[i] = i pe khatam LIS; parent[i] = usse pehle wala index
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            parent[i] = i;   // khud ka parent = start
            for (int prev = 0; prev < i; prev++) {
                if (nums[prev] < nums[i] && 1 + dp[prev] > dp[i]) {
                    dp[i] = 1 + dp[prev];
                    parent[i] = prev;
                }
            }

            if (dp[i] > dp[last]) last = i;   // Step 2: sabse lambi kahan khatam
        }

        // Step 3: parent ke saath peeche chalo
        List<Integer> lis = new ArrayList<>();
        lis.add(nums[last]);
        while (parent[last] != last) {
            last = parent[last];
            lis.add(nums[last]);
        }
        Collections.reverse(lis);   // ulta bana → seedha
        return lis;
    }
}
