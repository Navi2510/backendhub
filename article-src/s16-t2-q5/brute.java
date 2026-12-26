import java.util.*;

class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        if (n == 1) return nums[0];

        // Step 1: first aur last ek saath nahi → do linear problems: [0..n-2] aur [1..n-1]
        return Math.max(f(n - 2, 0, nums), f(n - 1, 1, nums));
    }

    // f(i, lo) = index lo..i tak non-adjacent max
    private int f(int i, int lo, int[] a) {
        if (i == lo) return a[lo];
        if (i < lo) return 0;
        int pick = a[i] + f(i - 2, lo, a);
        int notPick = f(i - 1, lo, a);
        return Math.max(pick, notPick);
    }
}
