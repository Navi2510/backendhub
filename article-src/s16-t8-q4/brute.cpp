class Solution {
public:
    int maxCoins(vector<int>& nums) {
        int n = (int)nums.size();

        vector<int> a(n + 2, 0);   // Step 0: dono taraf 1 jodo
        a[0] = 1;
        a[n + 1] = 1;
        for (int i = 0; i < n; i++) a[i + 1] = nums[i];
        return f(1, n, a);
    }

    // f(i, j) = balloons i..j ke max coins; k = is range me AAKHRI phootne wala
    int f(int i, int j, vector<int>& a) {
        if (i > j) return 0;   // Step 1: khaali range

        // Step 2: k aakhri → uske padosi tab a[i-1] aur a[j+1] honge
        int maxi = 0;
        for (int k = i; k <= j; k++) {
            int coins = a[i - 1] * a[k] * a[j + 1] + f(i, k - 1, a) + f(k + 1, j, a);
            maxi = max(maxi, coins);
        }
        return maxi;
    }
};
