import java.util.*;

class Solution {
    public boolean isSubsetSum(int[] arr, int sum) {
        int n = arr.length;
        boolean[] prev = new boolean[sum + 1];

        // Step 1: base row (index 0)
        prev[0] = true;
        if (arr[0] <= sum) prev[arr[0]] = true;

        // Step 2: har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            boolean[] cur = new boolean[sum + 1];
            cur[0] = true;
            for (int target = 1; target <= sum; target++) {
                boolean notTake = prev[target];
                boolean take = false;
                if (arr[i] <= target) take = prev[target - arr[i]];
                cur[target] = take || notTake;
            }
            prev = cur;
        }
        return prev[sum];
    }
}
