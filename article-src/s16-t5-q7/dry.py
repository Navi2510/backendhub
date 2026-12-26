from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
S1, S2 = 'abac', 'cab'; N, M = 4, 3
INP = 'str1 = "abac", str2 = "cab"'

from dpkit import tabS, stbl
FV = str

NAME = "f(i, j) tree: i, j = prefix lengths; edge ↖ = match, ↑ = drop s1 char, ← = drop s2 char"
def sv(a, R):
    i, j = a
    if i == 0 or j == 0: return 0, "empty prefix → 0"
    if S1[i - 1] == S2[j - 1]:
        v = 1 + R((i - 1, j - 1), "↖")
        return v, f"'{S1[i-1]}' == '{S2[j-1]}' → 1 + f({i-1},{j-1}) = {v}"
    u = R((i - 1, j), "↑"); l = R((i, j - 1), "←")
    return max(u, l), f"'{S1[i-1]}' ≠ '{S2[j-1]}' → max({u}, {l}) = {max(u, l)}"
brow = lambda j: 0
bcol = lambda i: 0
def cell(i, j, dp):
    if S1[i - 1] == S2[j - 1]:
        v = 1 + dp[i - 1][j - 1]
        return v, [(i - 1, j - 1)], f"'{S1[i-1]}' == '{S2[j-1]}' → 1 + dp[{i-1}][{j-1}] = {v}"
    v = max(dp[i - 1][j], dp[i][j - 1])
    return v, [(i - 1, j), (i, j - 1)], f"'{S1[i-1]}' ≠ '{S2[j-1]}' → max(up {dp[i-1][j]}, left {dp[i][j-1]}) = {v}"

s3, _, dp = tabS(S1, S2, brow, bcol, cell)
s3 = s3[:-1]
i, j = N, M; out = []; path = []
while i > 0 and j > 0:
    path.append((i, j))
    if S1[i - 1] == S2[j - 1]:
        out.append(S1[i - 1]); why = f"'{S1[i-1]}' == '{S2[j-1]}' → take it, go ↖"; i -= 1; j -= 1
    elif dp[i - 1][j] > dp[i][j - 1]:
        out.append(S1[i - 1])
        why = f"mismatch, up {dp[i-1][j]} > left {dp[i][j-1]} → go ↑"; i -= 1
    else:
        out.append(S2[j - 1])
        why = f"mismatch, up {dp[i-1][j]} ≤ left {dp[i][j-1]} → go ←"; j -= 1
    s3.append(gstep([stbl(dp, S1, S2, hl=[path[-1]], ok=path[:-1])], vars={"i": i, "j": j, "built (reversed)": "".join(out) or "∅"}, check=why, en="Walk back from (n, m).", hi="(n, m) se peeche chalo.", title="backtrack"))
while i > 0:
    out.append(S1[i - 1]); i -= 1
while j > 0:
    out.append(S2[j - 1]); j -= 1
s3.append(step(vars={"built (reversed)": "".join(out)}, check="copy what is left of either string", en="Leftover prefix.", hi="Bacha prefix.", title="leftover"))
res = "".join(reversed(out))
s3.append(gstep([stbl(dp, S1, S2, ok=path)], vars={"answer": res}, check=f"reverse the collected chars → \"{res}\"", final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": INP, "steps": s3}}
