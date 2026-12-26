import java.util.*;

class Solution {
    public int minDifference(int[] arr) {
        int n = arr.length, total = 0;
        for (int x : arr) total += x;

        // Step 1: har possible s1 (0..total) check → kya ye subset sum ban sakta hai?
        int mini = Integer.MAX_VALUE;
        for (int s1 = 0; s1 <= total; s1++) {
            if (f(n - 1, s1, arr)) {
                int s2 = total - s1;   // baaki sab doosre group me
                mini = Math.min(mini, Math.abs(s1 - s2));
            }
        }
        return mini;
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
