import java.util.*;

class Solution {
    public boolean canPartition(int[] nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        return f(nums.length - 1, target, nums);
    }

    private boolean f(int i, int target, int[] arr) {
        if (target == 0) return true;
        if (i == 0) return arr[0] == target;
        boolean notTake = f(i - 1, target, arr);
        boolean take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr);
        return take || notTake;
    }
}
