import java.util.*;

class Solution {
    static final int MOD = 1000000007;

    public int countPartitions(int[] arr, int d) {
        // Step 1: S1 - S2 = d, S1 + S2 = total → S2 = (total - d) / 2
        int total = 0;
        for (int x : arr) total += x;
        if (total - d < 0 || (total - d) % 2 == 1) return 0;   // negative ya odd → koi split nahi
        int target = (total - d) / 2;

        // Step 2: count subsets with sum = target
        return f(arr.length - 1, target, arr);
    }

    // f(i, target) = arr[0..i] me se kitne subsets ka sum = target
    private int f(int i, int target, int[] arr) {
        // Step 1: base index 0 (zero ho to 2 tareeke: lo ya mat lo)
        if (i == 0) {
            if (target == 0 && arr[0] == 0) return 2;
            if (target == 0 || target == arr[0]) return 1;
            return 0;
        }

        // Step 2: not pick + pick
        int notTake = f(i - 1, target, arr);
        int take = 0;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr);
        return (notTake + take) % MOD;
    }
}
