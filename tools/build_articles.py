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

ids, titles = [], {}
for d in sorted((p for p in src.iterdir() if p.is_dir() and p.name != "java-lectures"), key=lambda p: [int(x) if x.isdigit() else x for x in __import__("re").split(r"(\d+)", p.name)]):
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
    hinglish_walk(a)                                   # natural spoken Hinglish
    (out / f"{d.name}.json").write_text(json.dumps(a, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    ids.append(d.name); titles[d.name] = a["title"]
# Java: article-src/java-lectures/plan.json lists all lectures; NN.md holds the topics of lecture NN
# every lecture is one single page; its "##### " topics become the parts of that page
jl = src / "java-lectures"; steps = []
for sec in json.loads((jl / "plan.json").read_text(encoding="utf-8")):
    for lec in sec["lectures"]:
        n, md, fg = lec["n"], jl / f"{lec['n']:02d}.md", jl / f"{lec['n']:02d}_figs.py"
        step = {"title": f"Lecture {n}: {lec['title']}", "part": sec["title"], "subs": []}
        if md.exists():
            T = topicmd.lecture(md, runpy.run_path(str(fg))["FIG"] if fg.exists() else {}, n, lec["video"]); qs = []; inside = ""
            inside = " · ".join(a["title"] for a in T) if len(T) > 1 else ""; T = [topicmd.one_page(T, lec["title"])]
            for k, a in enumerate(T, 1):
                a["id"] = f"java-s{n}-t1-q{k}"
                for it in a["sections"]:
                    if it.get("codeKey"): it["code"] = code_for(jl, it["codeKey"])
                at = next((x["url"] for x in a["sections"] if x.get("url")), a["links"][0]["url"])
                qs.append([a["title"], at] + ([inside] if inside else []))  # no hinglish_walk: it turns "seedha" into "simple"
                (out / f"{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
                ids.append(a["id"]); titles[a["id"]] = a["title"]
            step["subs"].append({"title": lec["title"], "qs": qs})
        steps.append(step)
(root / "data" / "java.js").write_text("// made by tools/build_articles.py from article-src/java-lectures, do not edit by hand\nconst JAVA=" + json.dumps(steps, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
for f in out.glob("java-*.json"):
    if f.stem not in titles: f.unlink()   # pages that became part of a one-page lecture
(out / "index.json").write_text(json.dumps({"ids": ids, "titles": titles}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"built {len(ids)} articles")
