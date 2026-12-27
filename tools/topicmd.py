"""Reads article-src/java-lectures/NN.md: one file per lecture, many topics in it, each topic gets its own page.

##### Topic title
=== quick             one "- english || hinglish" per line (also for: === key)
=== sec 2:37 | English heading || Hinglish heading        (2:37 = where it is in the video, optional)
@fig name             picture from NN_figs.py    @code name   name.java    @output text (use \\n)
english text, then a line with ~~~, then the hinglish text
=== gotchas           "- mistake en || hi >> fix en || hi"

The page id is java-s<lecture>-t1-q<position>. Ticks are saved by id, so add new topics at the END of a lecture.
"""
import re
def pair(t):
    a, _, b = t.partition("||"); u = lambda x: x.strip().replace("\\|", "|")   # write \\|\\| for the || operator here
    return {"en": u(a), "hi": u(b or a)}
def secs(t):
    n = 0
    for p in t.split(":"): n = n * 60 + int(p)
    return n
def lecture(path, figs, n, vid):
    """one lecture file = many topics, each starting with '##### Title'"""
    return [topic(t, figs, n, vid, path.name) for t in re.split(r"^##### ", path.read_text(encoding="utf-8"), flags=re.M)[1:]]
def one_page(T, title):
    """join all topics of a lecture into one page: each topic becomes a part, revision points come first,
    questions and common mistakes are collected at the end"""
    if len(T) == 1: return T[0]
    A = {"type": "topic", "title": title, "links": T[0]["links"], "sections": [], "parts": [], "quick": {"en": [], "hi": []}, "gotchas": []}
    ask, no = {"en": [], "hi": []}, 0
    for t in T:
        A["parts"].append({"title": t["title"], "at": len(A["sections"]), "quick": len(t.get("quick", {"en": []})["en"])})
        for k in ("en", "hi"): A["quick"][k] += t.get("quick", {k: []})[k]
        A["gotchas"] += t.get("gotchas", [])
        if "keyPoints" in t: raise SystemExit(f"{title}: key points are not joined yet")
        for s in t["sections"]:
            if s["h"]["en"] != "Check yourself": A["sections"].append(s); continue
            for k in ("en", "hi"):
                c = iter(range(no + 1, no + 99)); ask[k].append(re.sub(r"^\*\*\d+\.", lambda m: f"**{next(c)}.", s["body"][k], flags=re.M))
            no += len(re.findall(r"^\*\*\d+\.", s["body"]["en"], flags=re.M))
    A["ask"] = {k: "\n\n".join(v) for k, v in ask.items()}
    return A
def topic(text, figs, n, vid, path):
    parts = re.split(r"^=== ", text, flags=re.M)
    A = {"type": "topic", "title": parts[0].strip(), "links": [{"name": f"Lecture {n} on YouTube", "url": f"https://www.youtube.com/watch?v={vid}"}], "sections": []}
    for p in parts[1:]:
        h, _, b = p.partition("\n"); b = b.strip("\n")
        if h.strip() in ("quick", "key"):
            q = [pair(l[2:]) for l in b.splitlines() if l.startswith("- ")]
            A["quick" if h.strip() == "quick" else "keyPoints"] = {k: [x[k] for x in q] for k in ("en", "hi")}
        elif h.strip() == "gotchas":
            A["gotchas"] = [dict(zip("mf", map(pair, l[2:].split(">>")))) for l in b.splitlines() if l.startswith("- ")]
        else:
            m = re.match(r"sec\s*([\d:]*)\s*\|(.*)", h); s = {"h": pair(m[2])}
            if m[1]: s["at"] = m[1]; s["url"] = f"https://www.youtube.com/watch?v={vid}&t={secs(m[1])}s"
            keep = []
            for l in b.splitlines():
                c = re.match(r"@(fig|code|output) (.*)", l)
                if not c: keep.append(l)
                elif c[1] == "fig": s["fig"] = figs[c[2].strip()]
                elif c[1] == "code": s["codeKey"] = c[2].strip()
                else: s["output"] = c[2].replace("\\n", "\n")
            t = "\n".join(keep).split("```"); t[1::2] = [x.replace("\n\n", "\n \n") for x in t[1::2]]   # the page splits paragraphs at empty lines
            en, sep, hi = "```".join(t).partition("\n~~~\n")
            if not sep: raise SystemExit(f"{path}: no ~~~ in section {h}")
            s["body"] = {"en": en.strip(), "hi": hi.strip()}; A["sections"].append(s)
    return A
