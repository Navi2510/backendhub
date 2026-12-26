import java.util.*;

class Solution {
    public int lengthOfLIS(int[] nums) {
        int n = nums.length;
        int[] tails = new int[n];   // tails[k] = length k+1 wali LIS ka sabse chhota possible last element
        int len = 0;

        for (int x : nums) {
            // Step 1: lower bound → pehla tails[pos] >= x
            int lo = 0, hi = len;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails[mid] < x) lo = mid + 1;
                else hi = mid;
            }

            // Step 2: replace (chhota tail) ya end me add (LIS badhi)
            tails[lo] = x;
            if (lo == len) len++;
        }
        return len;
    }
}
