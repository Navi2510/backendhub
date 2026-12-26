import java.util.*;

class Solution {
    public int matrixMultiplication(int[] arr) {
        int n = arr.length;
        return f(1, n - 1, arr);   // matrices 1..n-1
    }

    // f(i, j) = matrices i..j (matrix k ka size arr[k-1] x arr[k]) multiply karne ki min cost
    private int f(int i, int j, int[] arr) {
        // Step 1: ek hi matrix → koi multiplication nahi
        if (i == j) return 0;

        // Step 2: har partition k try → (i..k) * (k+1..j)
        int mini = Integer.MAX_VALUE;
        for (int k = i; k < j; k++) {
            int steps = arr[i - 1] * arr[k] * arr[j] + f(i, k, arr) + f(k + 1, j, arr);
            mini = Math.min(mini, steps);
        }
        return mini;
    }
}
