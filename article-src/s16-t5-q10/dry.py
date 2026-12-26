from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board
from dpkit import tabS, stbl
POST = None
SPREAD = 1.0
FV = str
FV = lambda v: 'T' if v else 'F'
S1, S2 = 'a*b', 'acb'; N, M = 3, 3
INP = 'p = "a*b" (rows), s = "acb" (columns)'

NAME = "f(i, j) tree: i = pattern prefix, j = string prefix; * → empty (↑) or eat (←)"
def sv(a, R):
    i, j = a
    if i == 0 and j == 0: return True, "both empty → T"
    if i == 0: return False, "pattern empty, string left → F"
    if j == 0:
        v = all(c == '*' for c in S1[:i]); return v, f"string empty → pattern '{S1[:i]}' all '*'? {FV(v)}"
    p, c = S1[i - 1], S2[j - 1]
    if p == c or p == '?':
        v = R((i - 1, j - 1), "↖"); return v, f"'{p}' matches '{c}' → f({i-1},{j-1}) = {FV(v)}"
    if p == '*':
        e = R((i - 1, j), "∅"); t = R((i, j - 1), "eat")
        return e or t, f"'*': empty {FV(e)} || eat '{c}' {FV(t)} = {FV(e or t)}"
    return False, f"'{p}' ≠ '{c}' → F"
brow = lambda j: j == 0
def bcol(i): return all(c == '*' for c in S1[:i])
def cell(i, j, dp):
    p, c = S1[i - 1], S2[j - 1]
    if p == c or p == '?':
        return dp[i - 1][j - 1], [(i - 1, j - 1)], f"'{p}' matches '{c}' → diagonal {FV(dp[i-1][j-1])}"
    if p == '*':
        v = dp[i - 1][j] or dp[i][j - 1]
        return v, [(i - 1, j), (i, j - 1)], f"'*' → up {FV(dp[i-1][j])} || left {FV(dp[i][j-1])} = {FV(v)}"
    return False, [], f"'{p}' ≠ '{c}' → F"

V = lambda a: {"i": a[0], "j": a[1]}
LAB = globals().get("LAB", lambda a, v: "=" + FV(v))
def view(c):
    return [stbl([[c.get((i, j)) for j in range(M + 1)] for i in range(N + 1)], S1, S2, FV, name="dp (memo)")]
s1, _ = rec(sv, (N, M), lambda a: f"{a[0]},{a[1]}", NAME, vars_fn=V, lab_fn=LAB, spread=SPREAD)
s2, _ = rec(sv, (N, M), lambda a: f"{a[0]},{a[1]}", "memo tree: ⚡ = answer already in dp", memo=True, view=view, vars_fn=V, lab_fn=LAB, spread=SPREAD)
if POST:
    for ss in (s1, s2):
        a, note = POST({N: {M: ss[-1]["vars"]["answer"]}})
        ss[-1]["vars"] = {"answer": a}; ss[-1]["check"] = note
s3, s4, _ = tabS(S1, S2, brow, bcol, cell, fv=FV, post=POST)
DRY = {"brute": {"input": INP, "steps": s1}, "better": {"input": INP, "steps": s2}, "optimal": {"input": INP, "steps": s3}, "space": {"input": INP, "steps": s4}}
