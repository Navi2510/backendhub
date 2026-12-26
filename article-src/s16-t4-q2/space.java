import java.util.*;

class Solution {
    public boolean canPartition(int[] nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        int n = nums.length;
        boolean[] prev = new boolean[target + 1];
        prev[0] = true;
        if (nums[0] <= target) prev[nums[0]] = true;

        // Step 3: sirf pichhli row
        for (int i = 1; i < n; i++) {
            boolean[] cur = new boolean[target + 1];
            cur[0] = true;
            for (int t = 1; t <= target; t++) {
                boolean notTake = prev[t];
                boolean take = false;
                if (nums[i] <= t) take = prev[t - nums[i]];
                cur[t] = take || notTake;
            }
            prev = cur;
        }
        return prev[target];
    }
}
