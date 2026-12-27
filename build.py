"""Build data.json and index.html from chapters.py and videos-found.tsv.
Run: python3 build.py   (no packages needed)
To add a video, add a line to videos-found.tsv (tab separated) and run again."""
import csv, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from chapters import CH
from summaries_en import EN

LANG = {"hi": "hi", "hinglish": "hinglish"}  # anything else -> unknown
ORDER = {"hi": 0, "hinglish": 1, "unknown": 2}
TOPICS = {}
tp = os.path.join(here, "topics.json")
if os.path.exists(tp):
    TOPICS = json.load(open(tp, encoding="utf-8"))
vids, courses = {}, []
with open(os.path.join(here, "videos-found.tsv"), encoding="utf-8") as f:
    for row in csv.reader(f, delimiter="\t"):
        if not row or row[0].startswith("#"):
            continue
        cls, sub, ch, vid, channel, title, lang, verified = row
        lang = LANG.get(lang, "unknown")
        item = {"id": vid, "channel": channel, "title": title, "lang": lang, "checked": verified == "y"}
        if TOPICS.get(vid):
            item["topics"] = TOPICS[vid]
        if ch == "PL":
            courses.append({"cls": cls, "sub": sub, **item})
            continue
        key = (cls, sub, int(ch))
        lst = vids.setdefault(key, [])
        if vid not in [v["id"] for v in lst]:
            lst.append(item)

chapters = []
for (cls, sub), rows in CH.items():
    for n, en, hi, summ, terms in rows:
        v = sorted(vids.get((cls, sub, n), []), key=lambda x: ORDER[x["lang"]])
        chapters.append({"cls": cls, "sub": sub, "n": n, "en": en, "hi": hi, "sum": summ, "sumEn": EN.get((cls, sub, n), ""), "terms": terms, "videos": v})

data = {"chapters": chapters, "courses": courses}
with open(os.path.join(here, "data.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
os.makedirs(os.path.join(here, "docs"), exist_ok=True)
open(os.path.join(here, "docs", "index.html"), "w", encoding="utf-8").write(tpl.replace("/*DATA*/null", blob))
missing = [f"{c['cls']}-{c['sub']}-{c['n']}" for c in chapters if not c["videos"]]
print(sum(1 for c in chapters for v in c["videos"] if v.get("topics")), "videos with topics;", len(chapters), "chapters,", sum(len(c["videos"]) for c in chapters), "videos,", len(courses), "courses; missing:", missing)
