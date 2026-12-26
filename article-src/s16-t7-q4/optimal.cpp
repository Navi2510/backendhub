class Solution {
public:
    vector<int> largestDivisibleSubset(vector<int>& nums) {
        int n = nums.size();

        sort(nums.begin(), nums.end());   // Step 1: sort → sirf "chhota bade ko divide kare" check karna
        vector<int> dp(n, 1), parent(n);
        int last = 0;

        // Step 2: LIS jaisa, condition: nums[i] % nums[prev] == 0
        for (int i = 0; i < n; i++) {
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
        vector<int> ans = {nums[last]};
        while (parent[last] != last) {
            last = parent[last];
            ans.push_back(nums[last]);
        }
        reverse(ans.begin(), ans.end());
        return ans;
    }
};
