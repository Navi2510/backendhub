class Solution {
public:
    int minDifference(vector<int>& arr) {
        int n = (int)arr.size(), total = 0;
        for (int x : arr) total += x;

        // Step 1: subset-sum, sirf pichhli row
        vector<bool> prev(total + 1, false);
        prev[0] = true;
        if (arr[0] <= total) prev[arr[0]] = true;
        for (int i = 1; i < n; i++) {
            vector<bool> cur(total + 1, false);
            cur[0] = true;
            for (int t = 1; t <= total; t++) {
                bool notTake = prev[t];
                bool take = false;
                if (arr[i] <= t) take = prev[t - arr[i]];
                cur[t] = take || notTake;
            }
            prev = cur;
        }

        // Step 2: reachable s1 se min diff
        int mini = INT_MAX;
        for (int s1 = 0; s1 <= total; s1++) {
            if (prev[s1]) mini = min(mini, abs(total - 2 * s1));
        }
        return mini;
    }
};
