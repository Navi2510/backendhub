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

        int num = 0;
        int limit = Integer.MAX_VALUE / 10;   // 214748364

        // Step 3: digits padho
        while (i < n && Character.isDigit(s.charAt(i))) {
            int digit = s.charAt(i) - '0';

            // multiply karne se PEHLE overflow check
            if (num > limit || (num == limit && digit > 7)) {
                return sign == 1 ? Integer.MAX_VALUE : Integer.MIN_VALUE;
            }

            num = num * 10 + digit;
            i++;
        }

        // Step 4: sign lagao
        return sign * num;
    }
}
