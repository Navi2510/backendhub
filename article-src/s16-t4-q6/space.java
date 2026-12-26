import java.util.*;

class Solution {
    public int knapsack(int W, int[] val, int[] wt) {
        int n = val.length;
        int[] prev = new int[W + 1];
        for (int cap = wt[0]; cap <= W; cap++) prev[cap] = val[0];

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            int[] cur = new int[W + 1];
            for (int cap = 0; cap <= W; cap++) {
                int notTake = prev[cap];
                int take = Integer.MIN_VALUE;
                if (wt[i] <= cap) take = val[i] + prev[cap - wt[i]];
                cur[cap] = Math.max(take, notTake);
            }
            prev = cur;
        }
        return prev[W];
    }
}
