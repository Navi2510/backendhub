import java.util.*;

class Solution {
    public int longestBitonicSequence(int[] nums) {
        int n = nums.length;
        int[] inc = new int[n];
        int[] dec = new int[n];

        // Step 1: inc[i] = i pe KHATAM increasing (left se)
        for (int i = 0; i < n; i++) {
            inc[i] = 1;
            for (int prev = 0; prev < i; prev++)
                if (nums[prev] < nums[i]) inc[i] = Math.max(inc[i], 1 + inc[prev]);
        }

        // Step 2: dec[i] = i se SHURU decreasing (right se)
        for (int i = n - 1; i >= 0; i--) {
            dec[i] = 1;
            for (int next = n - 1; next > i; next--)
                if (nums[next] < nums[i]) dec[i] = Math.max(dec[i], 1 + dec[next]);
        }

        // Step 3: peak i → inc + dec - 1 (peak do baar gina)
        int best = 0;
        for (int i = 0; i < n; i++) best = Math.max(best, inc[i] + dec[i] - 1);
        return best;
    }
}
