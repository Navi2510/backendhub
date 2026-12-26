import java.util.*;

class Solution {
    public List<Integer> largestDivisibleSubset(int[] nums) {
        int n = nums.length;

        Arrays.sort(nums);   // Step 1: sort → sirf "chhota bade ko divide kare" check karna
        int[] dp = new int[n], parent = new int[n];
        int last = 0;

        // Step 2: LIS jaisa, condition: nums[i] % nums[prev] == 0
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            parent[i] = i;
            for (int prev = 0; prev < i; prev++) {
                if (nums[i] % nums[prev] == 0 && 1 + dp[prev] > dp[i]) {
                    dp[i] = 1 + dp[prev];
                    parent[i] = prev;
                }
            }
            if (dp[i] > dp[last]) last = i;
        }

        // Step 3: parent se subset nikaalo
        List<Integer> ans = new ArrayList<>();
        ans.add(nums[last]);
        while (parent[last] != last) {
            last = parent[last];
            ans.add(nums[last]);
        }
        Collections.reverse(ans);
        return ans;
    }
}
