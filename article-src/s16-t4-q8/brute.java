import java.util.*;

class Solution {
    public int findTargetSumWays(int[] nums, int target) {
        // Step 1: S1 - S2 = target, S1 + S2 = total → S2 = (total - target) / 2
        int total = 0;
        for (int x : nums) total += x;
        if (total - target < 0 || (total - target) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int s2 = (total - target) / 2;

        // Step 2: '-' wale numbers ka sum s2 → count subsets with sum s2
        return f(nums.length - 1, s2, nums);
    }

    // f(i, target) = nums[0..i] me se kitne subsets ka sum = target
    private int f(int i, int target, int[] nums) {
        // Step 1: base index 0 (zero ho to 2 tareeke: lo ya mat lo)
        if (i == 0) {
            if (target == 0 && nums[0] == 0) return 2;
            if (target == 0 || target == nums[0]) return 1;
            return 0;
        }

        // Step 2: not pick + pick
        int notTake = f(i - 1, target, nums);
        int take = 0;
        if (nums[i] <= target) take = f(i - 1, target - nums[i], nums);
        return notTake + take;
    }
}
