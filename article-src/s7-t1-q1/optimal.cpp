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

        int num = 0;
        int limit = INT_MAX / 10;   // 214748364

        // Step 3: digits padho
        while (i < n && isdigit(s[i])) {
            int digit = s[i] - '0';

            // multiply karne se PEHLE overflow check
            if (num > limit || (num == limit && digit > 7)) {
                return sign == 1 ? INT_MAX : INT_MIN;
            }

            num = num * 10 + digit;
            i++;
        }

        // Step 4: sign lagao
        return sign * num;
    }
};
