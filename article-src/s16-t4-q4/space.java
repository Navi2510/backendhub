import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int perfectSum(int[] arr, int target) {
        int n = arr.length;
        int[] prev = new int[target + 1];
        prev[0] = (arr[0] == 0) ? 2 : 1;
        if (arr[0] != 0 && arr[0] <= target) prev[arr[0]] = 1;

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            int[] cur = new int[target + 1];
            for (int t = 0; t <= target; t++) {
                int notTake = prev[t];
                int take = 0;
                if (arr[i] <= t) take = prev[t - arr[i]];
                cur[t] = (notTake + take) % MOD;
            }
            prev = cur;
        }
        return prev[target];
    }
}
