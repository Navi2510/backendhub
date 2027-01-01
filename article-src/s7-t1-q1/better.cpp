class Solution {
public:
    int myAtoi(string s) {
        int n = s.size(), i = 0;

        // Step 1: leading spaces skip
        while (i < n && s[i] == ' ') i++;

        // Step 2: sign check
        int sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }

        // Step 3: digits ka kaam recursion karega
        return solve(s, i, 0, sign);
    }

    int solve(const string& s, int i, int num, int sign) {
        // base case 1: string khatam
        if (i == (int)s.size()) return sign * num;

        // base case 2: non-digit mila
        char ch = s[i];
        if (ch < '0' || ch > '9') return sign * num;

        int digit = ch - '0';
        int limit = INT_MAX / 10;

        // base case 3: overflow hone wala hai
        if (num > limit || (num == limit && digit > 7)) {
            return sign == 1 ? INT_MAX : INT_MIN;
        }

        // ye digit jod do, baaki string agli call dekhegi
        return solve(s, i + 1, num * 10 + digit, sign);
    }
};
