#!/usr/bin/env python3
"""Build articles/*.json from article-src/<question-id>/.

Question folder: article.json (text as {"en","hi"} pairs) + <approach-key>.java/.cpp
per approach. Topic folder: article.json with "type":"topic" and sections; a
section with "codeKey" pulls <codeKey>.java/.cpp.
Optional dry.py in a folder: defines DRY = {approach-or-codeKey: {...dry run...}},
so dry runs come from a real simulation instead of being typed by hand.
Run from the repo root:  python3 tools/build_articles.py
"""
import json, pathlib, runpy, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from hinglish import walk as hinglish_walk
import topicmd
import casing
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / "article-src", root / "articles"
sys.path.insert(0, str(root / "tools"))
out.mkdir(exist_ok=True)

def code_for(d, key, need_java=True):
    c = {}
    for lang in ("java", "cpp"):
        f = d / f"{key}.{lang}"
        if f.exists():
            c[lang] = f.read_text(encoding="utf-8").strip("\n")
    if need_java and "java" not in c:
        raise SystemExit(f"{d.name}: missing {key}.java")
    return c

def no_empty_symbol(items):
    # ∅ stays only for empty arrays (viewer shows [ ]) and empty-prefix headers in string-DP grids;
    # in checks, variable values and tree edge labels it becomes the word "empty"
    fix = lambda t: t.replace("'∅'", "empty").replace("∅", "empty") if isinstance(t, str) else t
    for it in items:
        for st in (it.get("dry") or {}).get("steps", []):
            if "check" in st: st["check"] = fix(st["check"])
            if isinstance(st.get("vars"), dict): st["vars"] = {k: fix(v) for k, v in st["vars"].items()}
            for t in st.get("trees") or []:
                t["edges"] = [e[:2] + [fix(e[2])] + e[3:] if len(e) > 2 else e for e in t.get("edges") or []]


ids, titles = [], {}
for d in sorted((p for p in src.iterdir() if p.is_dir() and not p.name.endswith("-lectures")), key=lambda p: [int(x) if x.isdigit() else x for x in __import__("re").split(r"(\d+)", p.name)]):
    if not (d / "article.json").exists():
        print(f"skip {d.name}: no article.json yet")
        continue
    a = json.loads((d / "article.json").read_text(encoding="utf-8"))
    a["id"] = d.name
    dry = runpy.run_path(str(d / "dry.py"))["DRY"] if (d / "dry.py").exists() else {}
    items = a["sections"] if a.get("type") == "topic" else a["approaches"]
    for it in items:
        key = it.get("codeKey") if a.get("type") == "topic" else it["key"]
        if key:
            it["code"] = code_for(d, key)
            if key in dry and "dry" not in it:
                it["dry"] = dry[key]
    no_empty_symbol(items)                             # variables/checks say "empty", not ∅
    hinglish_walk(a)                                   # natural spoken Hinglish
    a = casing.walk(a)                                 # capital and small letters
    (out / f"{d.name}.json").write_text(json.dumps(a, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    ids.append(d.name); titles[d.name] = a["title"]
# Lecture modules: article-src/<folder>/plan.json lists all lectures; NN.md holds the topics of lecture NN
# every lecture is one single page; its "##### " topics become the parts of that page
def lectures(folder, mod, const):
    jl, steps = src / folder, []
    for sec in json.loads((jl / "plan.json").read_text(encoding="utf-8")):
        for lec in sec["lectures"]:
            n, md, fg = lec["n"], jl / f"{lec['n']:02d}.md", jl / f"{lec['n']:02d}_figs.py"
            ti = casing.walk({"title": lec["title"]})["title"]
            step = {"title": f"Lecture {n}: {ti}", "part": casing.title(sec["title"]), "subs": []}
            if md.exists():
                T = topicmd.lecture(md, runpy.run_path(str(fg))["FIG"] if fg.exists() else {}, n, lec["video"])
                inside = " · ".join(casing.walk({"title": a["title"]})["title"] for a in T) if len(T) > 1 else ""; a = topicmd.one_page(T, lec["title"])
                a["id"] = f"{mod}-s{n}-t1-q1"
                for it in a["sections"]:
                    if it.get("codeKey"): it["code"] = code_for(jl, it["codeKey"])
                api = jl / f"{n:02d}_api.json"   # method examples, made by tools/java_methods.py: a last part before "Check yourself"
                if api.exists():
                    if "parts" not in a: raise SystemExit(f"{n}: method examples need a lecture with parts")
                    a["parts"].append({"title": "All the methods in code", "at": len(a["sections"]), "quick": 0})
                    a["sections"] += json.loads(api.read_text(encoding="utf-8"))
                at = next((x["url"] for x in a["sections"] if x.get("url")), a["links"][0]["url"])
                a = casing.walk(a)
                (out / f"{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
                ids.append(a["id"]); titles[a["id"]] = a["title"]   # no hinglish_walk: it turns "seedha" into "simple"
                step["subs"].append({"title": ti, "qs": [[a["title"], at] + ([inside] if inside else [])]})
            steps.append(step)
    (root / "data" / f"{mod}.js").write_text(f"// made by tools/build_articles.py from article-src/{folder}, do not edit by hand\nconst {const}=" + json.dumps(steps, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    for f in out.glob(f"{mod}-*.json"):
        if f.stem not in titles: f.unlink()   # pages that became part of a one-page lecture
lectures("java-lectures", "java", "JAVA")
lectures("spring-lectures", "springboot", "SPRINGBOOT")
(out / "index.json").write_text(json.dumps({"ids": ids, "titles": titles}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"built {len(ids)} articles")
