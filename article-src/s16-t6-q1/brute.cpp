class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = (int)prices.size(), best = 0;

        // Step 1: har buy din i, har sell din j > i
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                best = max(best, prices[j] - prices[i]);
            }
        }
        return best;
    }
};
