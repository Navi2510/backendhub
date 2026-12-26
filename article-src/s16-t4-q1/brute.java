import java.util.*;

class Solution {
    public boolean isSubsetSum(int[] arr, int sum) {
        int n = arr.length;
        return f(n - 1, sum, arr);
    }

    // f(i, target) = arr[0..i] me se koi subset target bana sakta hai?
    private boolean f(int i, int target, int[] arr) {
        // Step 1: base cases
        if (target == 0) return true;          // khaali subset → sum 0
        if (i == 0) return arr[0] == target;   // sirf ek element bacha

        // Step 2: not pick / pick
        boolean notTake = f(i - 1, target, arr);
        boolean take = false;
        if (arr[i] <= target) take = f(i - 1, target - arr[i], arr);

        return take || notTake;
    }
}
