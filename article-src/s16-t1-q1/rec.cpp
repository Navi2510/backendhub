#include <bits/stdc++.h>
using namespace std;

// Recursion: f(n) = f(n-1) + f(n-2) → same subproblems baar-baar
int f(int n) {
    if (n <= 1) return n;
    return f(n - 1) + f(n - 2);
}

int main() {
    cout << "fib(5) = " << f(5) << "\n";
}
