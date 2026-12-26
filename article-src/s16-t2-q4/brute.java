import java.util.*;

class Solution {
    public int rob(int[] nums) {
        return f(nums.length - 1, nums);
    }

    // f(i) = index 0..i tak non-adjacent ka max sum
    private int f(int i, int[] a) {
        // Step 1: base → index 0 pe sirf a[0]; i < 0 → kuch nahi
        if (i == 0) return a[0];
        if (i < 0) return 0;

        // Step 2: pick a[i] → i-1 nahi le sakte, i-2 pe jao
        int pick = a[i] + f(i - 2, a);

        // Step 3: not pick → i-1 pe jao
        int notPick = f(i - 1, a);
        return Math.max(pick, notPick);
    }
}
