class Solution {
public:
    vector<int> printLIS(vector<int>& nums) {
        int n = nums.size();
        vector<int> dp(n, 1), parent(n);
        int last = 0;

        // Step 1: dp[i] = i pe khatam LIS; parent[i] = usse pehle wala index
        for (int i = 0; i < n; i++) {
            parent[i] = i;   // khud ka parent = start
            for (int prev = 0; prev < i; prev++) {
                if (nums[prev] < nums[i] && 1 + dp[prev] > dp[i]) {
                    dp[i] = 1 + dp[prev];
                    parent[i] = prev;
                }
            }

            if (dp[i] > dp[last]) last = i;   // Step 2: sabse lambi kahan khatam
        }

        // Step 3: parent ke saath peeche chalo
        vector<int> lis = {nums[last]};
        while (parent[last] != last) {
            last = parent[last];
            lis.push_back(nums[last]);
        }
        reverse(lis.begin(), lis.end());   // ulta bana → seedha
        return lis;
    }
};
