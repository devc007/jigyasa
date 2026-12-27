"""Fetch topic jump points from each video's own YouTube description.

Uses only the YouTube Data API v3 (videos.list, part=snippet), about 1 quota unit
per 50 videos. No captions, transcripts or AI: if a description has no
timestamps, that video simply gets no topic list.

Run:
    YOUTUBE_API_KEY=your-key python3 fetch_topics.py
    python3 build.py

Writes topics.json: {"VIDEO_ID": [{"t": 252, "en": "Pythagoras theorem"}, ...]}.
A label written in Devanagari is stored under "hi", any other under "en".
Labels are kept exactly as the teacher wrote them; nothing is translated.
"""
import csv, json, os, re, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://www.googleapis.com/youtube/v3/videos"

# A timestamp: 4:12, 04:12, 1:04:12 (optionally in brackets).
TS = r"\(?\[?((?:\d{1,2}:)?\d{1,2}:\d{2})\]?\)?"
SEP = r"[\s\-–—:|•.)>]*"
LINE_TS_FIRST = re.compile(rf"^\s*(?:[▶►•*\-–—]\s*)?{TS}{SEP}(.+?)\s*$")
LINE_TS_LAST = re.compile(rf"^\s*(?:[▶►•*\-–—]\s*)?(.+?){SEP}{TS}\s*$")
DEVANAGARI = re.compile(r"[\u0900-\u097F]")


def secs(ts):
    parts = [int(p) for p in ts.split(":")]
    s = 0
    for p in parts:
        s = s * 60 + p
    return s


def clean(label):
    label = re.sub(r"https?://\S+", "", label)          # no links in labels
    label = re.sub(r"[#@]\S+", "", label)                # no hashtags or handles
    label = re.sub(r"\s+", " ", label).strip(" -–—:|•.")
    return label[:80]


def parse(description):
    """Return [{t, en|hi}] from a description, or [] if it has no real chapter list."""
    out = []
    for line in description.splitlines():
        m = LINE_TS_FIRST.match(line)
        if m:
            ts, label = m.group(1), m.group(2)
        else:
            m = LINE_TS_LAST.match(line)
            if not m:
                continue
            label, ts = m.group(1), m.group(2)
        label = clean(label)
        if not label or re.fullmatch(r"[\d:\s]+", label) or re.match(r"(?i)(am|pm)\b", label):
            continue
        out.append({"t": secs(ts), ("hi" if DEVANAGARI.search(label) else "en"): label})
    # Keep it only if it looks like a chapter list: it starts near 0:00, has at
    # least 2 entries, and the times go up in the order they were written.
    keep = []
    for x in out:
        if not keep:
            if x["t"] <= 60:
                keep.append(x)
        elif x["t"] > keep[-1]["t"]:
            keep.append(x)
    return keep if len(keep) >= 2 else []


def video_ids():
    ids = []
    with open(os.path.join(HERE, "videos-found.tsv"), encoding="utf-8") as f:
        for row in csv.reader(f, delimiter="\t"):
            if row and not row[0].startswith("#") and row[2] != "PL" and row[3] not in ids:
                ids.append(row[3])
    return ids


def fetch(ids, key):
    found = {}
    for i in range(0, len(ids), 50):
        q = urllib.parse.urlencode({"part": "snippet", "id": ",".join(ids[i:i + 50]), "key": key})
        with urllib.request.urlopen(f"{API}?{q}", timeout=30) as r:
            data = json.load(r)
        for item in data.get("items", []):
            found[item["id"]] = item["snippet"].get("description", "")
    return found


def main():
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        sys.exit("Set YOUTUBE_API_KEY first. See README.md, 'Topic jump points'.")
    ids = video_ids()
    descs = fetch(ids, key)
    topics = {vid: parse(descs[vid]) for vid in ids if vid in descs}
    topics = {k: v for k, v in topics.items() if v}
    with open(os.path.join(HERE, "topics.json"), "w", encoding="utf-8") as f:
        json.dump(topics, f, ensure_ascii=False, indent=1)
    missing = [v for v in ids if v not in descs]
    print(f"{len(ids)} videos, {len(descs)} read, {len(topics)} with topics, "
          f"{sum(len(v) for v in topics.values())} topics in all."
          + (f" Not returned by YouTube: {', '.join(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
