from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

T = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]; n = 4
def sv(a, R):
    i, j = a
    if i == n - 1: return T[i][j], f"last row → {T[i][j]}"
    d = R((i + 1, j), "↓"); g = R((i + 1, j + 1), "↘")
    return T[i][j] + min(d, g), f"{T[i][j]} + min({d}, {g}) = {T[i][j] + min(d, g)}"
V = lambda a: {"i": a[0], "j": a[1], "t[i][j]": T[a[0]][a[1]]}
s1, _ = rec(sv, (0, 0), lambda a: f"{a[0]},{a[1]}", "f(i, j) tree: ↓ = same column, ↘ = next column", vars_fn=V)
def view(c): return [board([[c.get((i, j), "·") if j <= i else "" for j in range(n)] for i in range(n)], "dp")]
s2, _ = rec(sv, (0, 0), lambda a: f"{a[0]},{a[1]}", "memo tree", memo=True, view=view, vars_fn=V)
dp = [[None if j <= i else "" for j in range(n)] for i in range(n)]
for j in range(n): dp[n - 1][j] = T[n - 1][j]
TB = [[T[i][j] if j <= i else "" for j in range(n)] for i in range(n)]
s3 = [gstep([board(TB, "triangle"), board(dp, "dp", ok=[(n - 1, j) for j in range(n)])], check="last row copied", en="Base row.", hi="Base row.", title="base")]
for i in range(n - 2, -1, -1):
    for j in range(i + 1):
        dp[i][j] = T[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1])
        s3.append(gstep([board(TB, "triangle", hl=[(i, j)]), board(dp, "dp", hl=[(i, j)], ok=[(i + 1, j), (i + 1, j + 1)])], vars={"i": i, "j": j}, check=f"dp[{i}][{j}] = {T[i][j]} + min({dp[i + 1][j]}, {dp[i + 1][j + 1]}) = {dp[i][j]}", en="Smaller of the two below.", hi="Neeche ke do me chhota.", title=f"({i},{j})"))
s3.append(gstep([board(dp, "dp", ok=[(0, 0)])], vars={"answer": dp[0][0]}, final=True, en="11.", hi="11."))
front = T[-1][:]; s4 = [step(arrays=[arr(front, "front")], check="front = last row", en="Base.", hi="Base.", title="base")]
for i in range(n - 2, -1, -1):
    cur = [T[i][j] + min(front[j], front[j + 1]) for j in range(i + 1)]
    s4.append(step(arrays=[arr(T[i], f"row {i}"), arr(front, "front"), arr(cur, "cur", hl=list(range(i + 1)))], vars={"i": i}, check=f"cur = {cur} → front = cur", en="Row above from the row below.", hi="Neeche wali row se upar wali.", title=f"row {i}"))
    front = cur
s4.append(step(arrays=[arr(front, "front", ok=[0])], vars={"answer": front[0]}, final=True, en="11.", hi="11."))
DRY = {"brute": {"input": "[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]", "steps": s1}, "better": {"input": "[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]", "steps": s2}, "optimal": {"input": "[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]", "steps": s3}, "space": {"input": "[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]", "steps": s4}}
