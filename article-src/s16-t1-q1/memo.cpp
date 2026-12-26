#include <bits/stdc++.h>
using namespace std;

// Memoization (top-down): pehle dp check, warna compute karke store
int f(int n, vector<int>& dp) {
    if (n <= 1) return n;
    if (dp[n] != -1) return dp[n];
    return dp[n] = f(n - 1, dp) + f(n - 2, dp);
}

int main() {
    vector<int> dp(6, -1);
    cout << "fib(5) = " << f(5, dp) << "\n";
}
