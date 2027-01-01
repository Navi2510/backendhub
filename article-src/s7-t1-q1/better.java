import java.util.*;

class Solution {
    public int myAtoi(String s) {
        int n = s.length(), i = 0;

        // Step 1: leading spaces skip
        while (i < n && s.charAt(i) == ' ') i++;

        // Step 2: sign check
        int sign = 1;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }

        // Step 3: digits ka kaam recursion karega
        return solve(s, i, 0, sign);
    }

    private int solve(String s, int i, int num, int sign) {
        // base case 1: string khatam
        if (i == s.length()) return sign * num;

        // base case 2: non-digit mila
        char ch = s.charAt(i);
        if (ch < '0' || ch > '9') return sign * num;

        int digit = ch - '0';
        int limit = Integer.MAX_VALUE / 10;

        // base case 3: overflow hone wala hai
        if (num > limit || (num == limit && digit > 7)) {
            return sign == 1 ? Integer.MAX_VALUE : Integer.MIN_VALUE;
        }

        // ye digit jod do, baaki string agli call dekhegi
        return solve(s, i + 1, num * 10 + digit, sign);
    }
}
