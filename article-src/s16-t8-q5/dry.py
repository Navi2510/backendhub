from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
from dpsim import rec, show1, grid as dgrid, fmt
from rectree import RT, board

from dpkit import itab, ibrd
S = "T|F&T"; N = len(S)
def tf(i, j, memo):
    pass
def sv(a, R):
    i, j, t = a
    if i == j:
        v = 1 if (S[i] == "T") == bool(t) else 0
        return v, f"'{S[i]}' is {'T' if t else 'F'}? → {v}"
    w = 0; parts = []
    for k in range(i + 1, j, 2):
        LT, LF, RT, RF = R((i, k - 1, 1), S[k]), R((i, k - 1, 0), S[k]), R((k + 1, j, 1), S[k]), R((k + 1, j, 0), S[k])
        op = S[k]
        if op == "&": x = LT * RT if t else LT * RF + LF * RT + LF * RF
        elif op == "|": x = LT * RT + LT * RF + LF * RT if t else LF * RF
        else: x = LT * RF + LF * RT if t else LT * RT + LF * RF
        parts.append(f"split '{op}': {x}"); w += x
    return w, "; ".join(parts) + f" → {w}"
V = lambda a: {"i": a[0], "j": a[1], "isTrue": a[2], "part": S[a[0]:a[1] + 1]}
s1, _ = rec(sv, (0, N - 1, 1), lambda a: f"{a[0]},{a[1]},{'T' if a[2] else 'F'}", "f(i, j, isTrue) tree: edge = operator split", vars_fn=V, spread=0.7)
def view(c): return [ibrd({(k[0], k[1]): f"{c.get((k[0], k[1], 1), '·')}/{c.get((k[0], k[1], 0), '·')}" for k in c}, 0, N - 1, name="dp (True/False)")]
s2, _ = rec(sv, (0, N - 1, 1), lambda a: f"{a[0]},{a[1]},{'T' if a[2] else 'F'}", "memo tree", memo=True, view=view, vars_fn=V, spread=0.7)
TT = {}
def base(i, j):
    if i % 2 or j % 2: return "" if j >= i else None
    if i == j:
        TT[(i, j)] = (1, 0) if S[i] == "T" else (0, 1)
        return f"{TT[(i, j)][0]}/{TT[(i, j)][1]}"
    return None
def cell(i, j, dp):
    t = f_ = 0; deps = []; parts = []
    for k in range(i + 1, j, 2):
        LT, LF = TT[(i, k - 1)]; RT, RF = TT[(k + 1, j)]; op = S[k]
        if op == "&": a, b = LT * RT, LT * RF + LF * RT + LF * RF
        elif op == "|": a, b = LT * RT + LT * RF + LF * RT, LF * RF
        else: a, b = LT * RF + LF * RT, LT * RT + LF * RF
        t += a; f_ += b; deps += [(i, k - 1), (k + 1, j)]; parts.append(f"'{op}' → T {a}, F {b}")
    TT[(i, j)] = (t, f_)
    return f"{t}/{f_}", deps, "; ".join(parts) + f" → True {t}, False {f_}"
s3, dp = itab(0, N - 1, base, cell, name="dp[i][j] = True/False")
s3.append(step(vars={"answer": TT[(0, N - 1)][0]}, check=f"answer = True count of the whole string = {TT[(0, N - 1)][0]}", final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": 's = "T|F&T"', "steps": s1}, "better": {"input": 's = "T|F&T"', "steps": s2}, "optimal": {"input": 's = "T|F&T"', "steps": s3}}
