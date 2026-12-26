from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

Gd = [[3, 1, 1], [2, 5, 1]]; n, m = 2, 3
def sv(a, R):
    i, j1, j2 = a
    if not (0 <= j1 < m and 0 <= j2 < m): return -10**8, "outside → −∞"
    here = Gd[i][j1] if j1 == j2 else Gd[i][j1] + Gd[i][j2]
    if i == n - 1: return here, f"last row: here = {here}"
    best = None; arg = None
    for d1 in (-1, 0, 1):
        for d2 in (-1, 0, 1):
            v = R((i + 1, j1 + d1, j2 + d2), f"{d1:+d}{d2:+d}".replace("+0", "0").replace("-0", "0"))
            if best is None or v > best: best, arg = v, (j1 + d1, j2 + d2)
    return here + best, f"here {here} + best move to cols {arg} ({best}) = {here + best}"
tx = lambda a: "out" if not (0 <= a[1] < m and 0 <= a[2] < m) else f"{a[1]},{a[2]}"
V = lambda a: {"i": a[0], "j1 (Alice)": a[1], "j2 (Bob)": a[2]}
s1, _ = rec(sv, (0, 0, m - 1), tx, "f(i, j1, j2) tree: node = j1,j2; 9 moves to row 1", vars_fn=V, spread=0.75)
def view(c): return [board([[c.get((1, a, b), "·") for b in range(m)] for a in range(m)], "dp[1][j1][j2]")]
s2, _ = rec(sv, (0, 0, m - 1), tx, "memo tree (row 1 table filled once)", memo=True, view=view, vars_fn=V, spread=0.75)
H = lambda i, a, b: Gd[i][a] if a == b else Gd[i][a] + Gd[i][b]
last = [[H(1, a, b) for b in range(m)] for a in range(m)]
s3 = [gstep([board(Gd, "grid"), board(last, "dp[1][j1][j2]", ok=[(a, b) for a in range(m) for b in range(m)])], check="last row: dp[1][j1][j2] = cherries at (j1, j2)", en="Base table (rows = j1, cols = j2).", hi="Base table (rows = j1, cols = j2).", title="base row 1")]
row0 = [["·"] * m for _ in range(m)]
for a in range(m):
    for b in range(m):
        opts = [(x, y) for x in (a - 1, a, a + 1) for y in (b - 1, b, b + 1) if 0 <= x < m and 0 <= y < m]
        bx = max(opts, key=lambda p: last[p[0]][p[1]])
        row0[a][b] = H(0, a, b) + last[bx[0]][bx[1]]
        s3.append(gstep([board(Gd, "grid", hl=[(0, a), (0, b)]), board(last, "dp[1]", ok=opts, hl=[bx]), board(row0, "dp[0][j1][j2]", hl=[(a, b)])], vars={"j1": a, "j2": b, "here": H(0, a, b)}, check=f"dp[0][{a}][{b}] = here {H(0, a, b)} + best of {len(opts)} moves dp[1]{list(bx)} = {last[bx[0]][bx[1]]} → {row0[a][b]}", en="Best reachable pair below.", hi="Neeche ka best pair.", title=f"({a},{b})"))
s3.append(gstep([board(row0, "dp[0]", ok=[(0, m - 1)])], vars={"answer": row0[0][m - 1]}, final=True, en="Answer = dp[0][0][m−1].", hi="Answer = dp[0][0][m−1]."))
s4 = [gstep([board(last, "front = row 1 table")], check="front = last row table", en="Only one m×m table kept.", hi="Sirf ek m×m table.", title="front"),
      gstep([board(last, "front"), board(row0, "cur = row 0 table", hl=[(0, m - 1)])], check="cur built from front exactly like tabulation; front = cur", en="Then front = cur.", hi="Phir front = cur.", title="row 0"),
      step(vars={"answer": row0[0][m - 1]}, final=True, en="11.", hi="11.")]
DRY = {"brute": {"input": "[[3, 1, 1], [2, 5, 1]]", "steps": s1}, "better": {"input": "[[3, 1, 1], [2, 5, 1]]", "steps": s2}, "optimal": {"input": "[[3, 1, 1], [2, 5, 1]]", "steps": s3}, "space": {"input": "[[3, 1, 1], [2, 5, 1]]", "steps": s4}}
