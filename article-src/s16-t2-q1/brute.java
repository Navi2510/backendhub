import java.util.*;

class Solution {
    public int climbStairs(int n) {
        // Step 1: base → 0 ya 1 step pe ek hi tareeka
        if (n <= 1) return 1;

        // Step 2: last move 1 step tha ya 2 step → dono ke tareeke jodo
        return climbStairs(n - 1) + climbStairs(n - 2);
    }
}
