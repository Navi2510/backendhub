class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = (int)prices.size();
        vector<int> front2(2, 0);   // dp[ind + 2]
        vector<int> front1(2, 0);   // dp[ind + 1]

        // Step 1: sirf agle do din chahiye
        for (int ind = n - 1; ind >= 0; ind--) {
            vector<int> cur(2, 0);
            cur[1] = max(-prices[ind] + front1[0], front1[1]);
            cur[0] = max(prices[ind] + front2[1], front1[0]);
            front2 = front1;
            front1 = cur;
        }
        return front1[1];
    }
};
