class Solution {
public:
    bool isSubsetSum(vector<int>& arr, int sum) {
        int n = (int)arr.size();
        vector<bool> prev(sum + 1, false);

        // Step 1: base row (index 0)
        prev[0] = true;
        if (arr[0] <= sum) prev[arr[0]] = true;

        // Step 2: har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            vector<bool> cur(sum + 1, false);
            cur[0] = true;
            for (int target = 1; target <= sum; target++) {
                bool notTake = prev[target];
                bool take = false;
                if (arr[i] <= target) take = prev[target - arr[i]];
                cur[target] = take || notTake;
            }
            prev = cur;
        }
        return prev[sum];
    }
};
