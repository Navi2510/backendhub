class Solution {
public:
    int knapsack(int W, vector<int>& val, vector<int>& wt) {
        int n = (int)val.size();
        vector<int> prev(W + 1, 0);
        for (int cap = wt[0]; cap <= W; cap++) prev[cap] = val[0];

        // Step 1: har row sirf pichhli row se
        for (int i = 1; i < n; i++) {
            vector<int> cur(W + 1, 0);
            for (int cap = 0; cap <= W; cap++) {
                int notTake = prev[cap];
                int take = INT_MIN;
                if (wt[i] <= cap) take = val[i] + prev[cap - wt[i]];
                cur[cap] = max(take, notTake);
            }
            prev = cur;
        }
        return prev[W];
    }
};
