class Solution {
public:
    int knapsack(int W, vector<int>& val, vector<int>& wt) {
        return f((int)val.size() - 1, W, val, wt);
    }

    // f(i, cap) = items 0..i, capacity cap → max value
    int f(int i, int cap, vector<int>& val, vector<int>& wt) {
        // Step 1: base → sirf item 0, fit ho to le lo
        if (i == 0) return (wt[0] <= cap) ? val[0] : 0;

        // Step 2: not take / take
        int notTake = f(i - 1, cap, val, wt);
        int take = INT_MIN;
        if (wt[i] <= cap) take = val[i] + f(i - 1, cap - wt[i], val, wt);
        return max(take, notTake);
    }
};
