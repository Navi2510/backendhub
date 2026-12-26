"""DP dry-run helpers.
rec(...)  : recursion / memoization tree (rectree) from a tiny solver written as
            solve(args, R) -> (value, why)   where R(args, edge) makes a child call.
tab(...)  : tabulation steps, one card per cell (or per row), dp shown as array or grid.
"""
from rectree import RT, board
from dryhelp import arr, step, mstep
from treesim import lst


def rec(solve, root, text, name, memo=False, view=None, vars_fn=None, spread=1.0, wide=None, final_note=None, lab_fn=None):
    t = RT(name, spread=spread)
    cache = {}
    lab_fn = lab_fn or (lambda a, v: f"={v}")

    def extra():
        return view(cache) if (view and memo) else []

    def R(args, edge=None):
        key = args if isinstance(args, tuple) else (args,)
        vv = vars_fn(args) if vars_fn else {"args": str(args)}
        if memo and key in cache:
            t.call(text(args), edge=edge)
            t.snap(f"f{fmt(args)}: dp already has {cache[key]} → return it (no recursion)", en="Memo hit — this subtree is skipped.", hi="Memo hit — ye subtree skip.", title="memo hit", vars=vv, extra=extra())
            t.ret("⚡" + str(cache[key])); return cache[key]
        t.call(text(args), edge=edge)
        t.snap(f"call f{fmt(args)}", en="Enter the call.", hi="Call me ghuse.", title=f"f{fmt(args)}", vars=vv, extra=extra())
        v, why = solve(args, R)
        if memo: cache[key] = v
        t.label(lab_fn(args, v))
        t.snap(f"f{fmt(args)} = {why}" + (f" → store dp{fmt(args)} = {v}" if memo else ""), en="Return to the parent.", hi="Parent ko return.", title=f"= {v}", vars={**vv, "return": v}, extra=extra())
        t.ret(); return v

    res = R(root)
    t.snap(final_note or f"answer f{fmt(root)} = {res}", en="Done.", hi="Done.", final=True, vars={"answer": res}, extra=extra(), cur=None)
    return t.steps(wide=wide), res


def fmt(a):
    return "(" + ", ".join(map(str, a)) + ")" if isinstance(a, tuple) else f"({a})"


def show1(dp, name="dp", hl=None, ok=None, idx_from=0):
    vals = ["·" if v is None else v for v in dp]
    return arr(vals, name, hl=hl, ok=ok)


def grid(dp, name="dp", hl=(), ok=()):
    return board([["·" if v is None else v for v in row] for row in dp], name, hl=hl, ok=ok)
