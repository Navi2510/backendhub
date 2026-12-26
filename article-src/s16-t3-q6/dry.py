from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

A = [[2, 1, 3], [6, 5, 4], [7, 8, 9]]; n = m = 3
def sv(a, R):
    if a == "top":
        vals = [R((n - 1, j), f"j{j}") for j in range(m)]
        return min(vals), "min(" + ", ".join(map(str, vals)) + f") = {min(vals)}"
    i, j = a
    if j < 0 or j >= m: return 10**9, "outside → ∞"
    if i == 0: return A[0][j], f"row 0 → {A[0][j]}"
    x = [R((i - 1, j - 1), "↖"), R((i - 1, j), "↑"), R((i - 1, j + 1), "↗")]
    show = ["∞" if v >= 10**9 else v for v in x]
    return A[i][j] + min(x), f"{A[i][j]} + min({show[0]}, {show[1]}, {show[2]}) = {A[i][j] + min(x)}"
tx = lambda a: "min" if a == "top" else ("out" if a[1] < 0 or a[1] >= m else f"{a[0]},{a[1]}")
V = lambda a: {} if a == "top" else {"i": a[0], "j": a[1]}
s1, _ = rec(sv, "top", tx, "tree: try every last-row cell, each looks at 3 parents above", vars_fn=V, spread=0.5)
def view(c): return [board([[c.get((i, j), "·") for j in range(m)] for i in range(n)], "dp")]
s2, _ = rec(sv, "top", tx, "memo tree", memo=True, view=view, vars_fn=V, spread=0.6)
dp = [[None] * m for _ in range(n)]
dp[0] = A[0][:]
s3 = [gstep([board(A, "matrix"), board(dp, "dp", ok=[(0, j) for j in range(m)])], check="row 0 copied", en="Base.", hi="Base.", title="base")]
for i in range(1, n):
    for j in range(m):
        par = [(i - 1, c) for c in (j - 1, j, j + 1) if 0 <= c < m]
        dp[i][j] = A[i][j] + min(dp[r][c] for r, c in par)
        s3.append(gstep([board(A, "matrix", hl=[(i, j)]), board(dp, "dp", hl=[(i, j)], ok=par)], vars={"i": i, "j": j}, check=f"dp[{i}][{j}] = {A[i][j]} + min(" + ", ".join(str(dp[r][c]) for r, c in par) + f") = {dp[i][j]}", en="Best parent above.", hi="Upar ka best parent.", title=f"({i},{j})"))
s3.append(gstep([board(dp, "dp", ok=[(n - 1, j) for j in range(m)])], vars={"answer": min(dp[n - 1])}, final=True, en="min of the last row.", hi="Last row ka min."))
prev = A[0][:]; s4 = [step(arrays=[arr(prev, "prev")], check="prev = row 0", en="Base.", hi="Base.", title="base")]
for i in range(1, n):
    cur = [A[i][j] + min(prev[c] for c in (j - 1, j, j + 1) if 0 <= c < m) for j in range(m)]
    s4.append(step(arrays=[arr(A[i], f"row {i}"), arr(prev, "prev"), arr(cur, "cur", hl=list(range(m)))], vars={"i": i}, check=f"cur = {cur}", en="Next row.", hi="Agli row.", title=f"row {i}"))
    prev = cur
s4.append(step(arrays=[arr(prev, "prev")], vars={"answer": min(prev)}, final=True, en="13.", hi="13."))
DRY = {"brute": {"input": "[[2, 1, 3], [6, 5, 4], [7, 8, 9]]", "steps": s1}, "better": {"input": "[[2, 1, 3], [6, 5, 4], [7, 8, 9]]", "steps": s2}, "optimal": {"input": "[[2, 1, 3], [6, 5, 4], [7, 8, 9]]", "steps": s3}, "space": {"input": "[[2, 1, 3], [6, 5, 4], [7, 8, 9]]", "steps": s4}}
