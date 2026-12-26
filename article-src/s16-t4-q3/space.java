import java.util.*;

class Solution {
    public int minDifference(int[] arr) {
        int n = arr.length, total = 0;
        for (int x : arr) total += x;

        // Step 1: subset-sum, sirf pichhli row
        boolean[] prev = new boolean[total + 1];
        prev[0] = true;
        if (arr[0] <= total) prev[arr[0]] = true;
        for (int i = 1; i < n; i++) {
            boolean[] cur = new boolean[total + 1];
            cur[0] = true;
            for (int t = 1; t <= total; t++) {
                boolean notTake = prev[t];
                boolean take = false;
                if (arr[i] <= t) take = prev[t - arr[i]];
                cur[t] = take || notTake;
            }
            prev = cur;
        }

        // Step 2: reachable s1 se min diff
        int mini = Integer.MAX_VALUE;
        for (int s1 = 0; s1 <= total; s1++) {
            if (prev[s1]) mini = Math.min(mini, Math.abs(total - 2 * s1));
        }
        return mini;
    }
}
