import java.util.*;

class Solution {
    public int lengthOfLIS(int[] nums) {
        return f(0, -1, nums);
    }

    // f(ind, prev) = ind se aage longest increasing subsequence, jab last liya element nums[prev] tha
    private int f(int ind, int prev, int[] nums) {
        // Step 1: array khatam
        if (ind == nums.length) return 0;

        // Step 2: not take
        int len = f(ind + 1, prev, nums);

        // Step 3: take → sirf tab jab pehla element ho ya bada ho
        if (prev == -1 || nums[ind] > nums[prev]) len = Math.max(len, 1 + f(ind + 1, ind, nums));
        return len;
    }
}
