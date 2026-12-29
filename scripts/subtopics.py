"""Sort each question into a detailed syllabus topic of its bank topic, by the
keyword lists in coverage.py. A question that fits none, or a topic with
fewer than MIN questions, goes to "<topic>: mixed questions"."""
import collections
import re

import coverage

MIN = 8
# Bank topics whose keyword section has another name; a topic listed here with
# several sections uses them all, and a topic in neither uses every section.
SECTIONS = {
    "mathematics": {
        "Numbers & Computation": ["Number & Numeration"],
        "Geometry & Measurement": ["Geometry & Mensuration"],
        "Data, Statistics & Probability": ["Statistics & Probability"],
    },
    "physical-health-education": {
        "Health Concepts & Personal Hygiene": ["Health Concepts & Hygiene"],
    },
    "english-language": {
        "Comprehension & Vocabulary": ["Comprehension", "Vocabulary"],
        "Oral & Functional English": ["Oral English", "Writing & Functional"],
        "Literature & Poetry": ["Literature"],
    },
}
PASSAGE = re.compile(r"^(passage|read the (passage|text))", re.I)
FORCED = [("mathematics", re.compile(r"standard form", re.I), "Standard form")]


def classify(slug, questions, topics):
    rules = coverage.SUB[slug]
    sections = {s for s, _, _ in rules}
    renamed = SECTIONS.get(slug, {})
    # A name used under two bank topics would make two topics share a tag.
    pools = {}
    for t in topics:
        use = renamed.get(t) or ([t] if t in sections else sections)
        pools[t] = [(n, re.compile(p, re.I)) for s, n, p in rules if s in use]
    df = collections.Counter()
    for q in questions:
        text = q["q"] + " " + q["options"]["ABCD".index(q["answer"])]
        for n, rx in pools[q["topic"]]:
            df[n] += bool(rx.search(text))
    chosen = {}
    for q in questions:
        answer = q["options"]["ABCD".index(q["answer"])]
        best = None
        forced = next((n for s, rx, n in FORCED if s == slug and rx.search(q["q"])
                       and any(n == m for m, _ in pools[q["topic"]])), None)
        if forced:
            best = (0, forced)
        elif not PASSAGE.search(q["q"]):
            for n, rx in pools[q["topic"]]:
                hits = len({m.group(0).lower() for m in rx.finditer(q["q"])})
                hits += 0.8 * len({m.group(0).lower() for m in rx.finditer(answer)})
                if hits:
                    score = (hits / df[n] ** 0.5, n)
                    if best is None or score > best:
                        best = score
        chosen[q["id"]] = best[1] if best else None
    # Same detailed name under two bank topics: keep it under the bigger one.
    count = collections.Counter((q["topic"], chosen[q["id"]]) for q in questions)
    home = {}
    for (t, n), c in count.items():
        if n and c > count.get((home.get(n), n), 0):
            home[n] = t
    out = {}
    for q in questions:
        n = chosen[q["id"]]
        ok = n and home[n] == q["topic"] and count[(q["topic"], n)] >= MIN
        out[q["id"]] = n if ok else f"{q['topic']}: mixed questions"
    # A mixed group too small to practise joins the topic's largest group.
    for t in topics:
        mixed = f"{t}: mixed questions"
        ids = [q["id"] for q in questions if q["topic"] == t]
        groups = collections.Counter(out[i] for i in ids)
        if 0 < groups[mixed] < 5 and len(groups) > 1:
            big = max((g for g in groups if g != mixed), key=lambda g: groups[g])
            for i in ids:
                if out[i] == mixed:
                    out[i] = big
    return out
