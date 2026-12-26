import java.util.*;

class Solution {
    public int findTargetSumWays(int[] nums, int target) {
        // Step 1: S1 - S2 = target, S1 + S2 = total → S2 = (total - target) / 2
        int total = 0;
        for (int x : nums) total += x;
        if (total - target < 0 || (total - target) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int s2 = (total - target) / 2;

        // Step 2: count, ek row
        int n = nums.length;
        int[] prev = new int[s2 + 1];
        prev[0] = (nums[0] == 0) ? 2 : 1;
        if (nums[0] != 0 && nums[0] <= s2) prev[nums[0]] = 1;

        // har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            int[] cur = new int[s2 + 1];
            for (int t = 0; t <= s2; t++) {
                int notTake = prev[t];
                int take = 0;
                if (nums[i] <= t) take = prev[t - nums[i]];
                cur[t] = notTake + take;
            }
            prev = cur;
        }
        return prev[s2];
    }
}
