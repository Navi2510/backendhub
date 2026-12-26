class Solution {
public:
    bool canPartition(vector<int>& nums) {
        // Step 1: total odd → do barabar hisse possible hi nahi
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;

        // Step 2: kya total/2 ka subset hai?
        int target = total / 2;
        int n = (int)nums.size();
        vector<bool> prev(target + 1, false);
        prev[0] = true;
        if (nums[0] <= target) prev[nums[0]] = true;

        // Step 3: sirf pichhli row
        for (int i = 1; i < n; i++) {
            vector<bool> cur(target + 1, false);
            cur[0] = true;
            for (int t = 1; t <= target; t++) {
                bool notTake = prev[t];
                bool take = false;
                if (nums[i] <= t) take = prev[t - nums[i]];
                cur[t] = take || notTake;
            }
            prev = cur;
        }
        return prev[target];
    }
};
