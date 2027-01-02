import java.util.*;

class Solution {
    private static final int[] DR = {1, 0, 0, -1};   // D, L, R, U ke row/col changes (alphabetical)
    private static final int[] DC = {0, -1, 1, 0};
    private static final char[] DIR = {'D', 'L', 'R', 'U'};

    private void solve(int r, int c, int[][] m, boolean[][] vis, String path, List<String> ans) {
        int n = m.length;
        if (r == n - 1 && c == n - 1) {   // base case: exit → save
            ans.add(path);
            return;
        }

        vis[r][c] = true;   // Step 1: mark

        for (int k = 0; k < 4; k++) {   // Step 2: chaaron directions
            int nr = r + DR[k], nc = c + DC[k];
            // andar, khula, aur visited nahi
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc] && m[nr][nc] == 1) {
                solve(nr, nc, m, vis, path + DIR[k], ans);   // path + DIR[k] nayi string, undo nahi
            }
        }

        vis[r][c] = false;   // Step 3: backtrack (sirf vis, path apne aap purana)
    }

    public List<String> findPath(int[][] mat) {
        List<String> ans = new ArrayList<>();
        int n = mat.length;
        if (mat[0][0] == 0 || mat[n - 1][n - 1] == 0) return ans;   // start/end band → khaali
        solve(0, 0, mat, new boolean[n][n], "", ans);
        return ans;
    }
}
