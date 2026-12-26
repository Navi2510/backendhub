import java.util.*;

class Solution {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        return f(0, arr, k);
    }

    // f(i) = arr[i..] ka max sum (front partition, har part <= k)
    private int f(int i, int[] arr, int k) {
        int n = arr.length;

        if (i == n) return 0;   // Step 1: kuch nahi bacha

        // Step 2: pehla part arr[i..j], length <= k
        int len = 0, maxEl = Integer.MIN_VALUE, best = Integer.MIN_VALUE;
        for (int j = i; j < Math.min(n, i + k); j++) {
            len++;
            maxEl = Math.max(maxEl, arr[j]);
            best = Math.max(best, len * maxEl + f(j + 1, arr, k));
        }
        return best;
    }
}
