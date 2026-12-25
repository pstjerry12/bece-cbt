#!/usr/bin/env python3
"""Audit the Junior WAEC bank: duplicates, spelling and style problems.

python3 scripts/audit_bank.py  -> writes /home/claude/audit/issues.json
"""
import json
import re
import collections
from pathlib import Path

from rapidfuzz import fuzz, process
from spellchecker import SpellChecker

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "flutter_examready" / "assets" / "data"
OUT = Path("/home/claude/audit")
OUT.mkdir(exist_ok=True)

FOREIGN = {"french-language", "hausa", "igbo-language"}  # not spell-checked as English


def norm(t: str) -> str:
    t = t.lower().replace("’", "'")
    t = re.sub(r"[^a-z0-9à-ÿ' ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def load():
    subjects = {}
    for f in sorted(SRC.glob("*.json")):
        if f.name == "index.json":
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        subjects[f.stem] = d
    return subjects


def main():
    subjects = load()
    issues = collections.defaultdict(list)  # (slug,id) -> [(kind, detail)]
    groups = []  # duplicate groups

    def add(slug, qid, kind, detail):
        issues[f"{slug}:{qid}"].append([kind, detail])

    all_norm = collections.defaultdict(list)
    for slug, d in subjects.items():
        qs = d["questions"]
        texts = [norm(q["q"]) for q in qs]
        for q, t in zip(qs, texts):
            all_norm[t].append((slug, q["id"]))
        correct = [norm(q["options"]["ABCD".index(q["answer"])]) for q in qs]
        optsets = [frozenset(norm(o) for o in q["options"]) for q in qs]

        # Exact duplicates of the question text in this subject.
        by_text = collections.defaultdict(list)
        for i, t in enumerate(texts):
            by_text[t].append(i)
        seen_pairs = set()
        for t, idx in by_text.items():
            if len(idx) > 1:
                ids = [qs[i]["id"] for i in idx]
                same_answer = len({correct[i] for i in idx}) == 1
                groups.append({"subject": slug, "kind": "exact", "ids": ids, "same_answer": same_answer})
                for i in idx:
                    add(slug, qs[i]["id"], "duplicate (same question)",
                        "Same as " + ", ".join(f"#{x}" for x in ids if x != qs[i]["id"])
                        + ("" if same_answer else " — and the answers differ!"))
                for a in idx:
                    for b in idx:
                        seen_pairs.add((a, b))

        # Same four options and the same answer, whatever the wording.
        by_opts = collections.defaultdict(list)
        for i, q in enumerate(qs):
            by_opts[(optsets[i], correct[i])].append(i)
        for key, idx in by_opts.items():
            idx = [i for i in idx]
            if len(idx) > 1:
                ids = [qs[i]["id"] for i in idx]
                groups.append({"subject": slug, "kind": "same-options", "ids": ids, "same_answer": True})
                for i in idx:
                    add(slug, qs[i]["id"], "repeat (same options and answer)",
                        "Like " + ", ".join(f"#{x}" for x in ids if x != qs[i]["id"]))
                for a in idx:
                    for b in idx:
                        seen_pairs.add((a, b))

        # Near duplicates: very similar wording and the same answer or options.
        scores = process.cdist(texts, texts, scorer=fuzz.token_sort_ratio, score_cutoff=88, workers=2)
        parent = list(range(len(qs)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i in range(len(qs)):
            row = scores[i]
            for j in range(i + 1, len(qs)):
                if row[j] and (i, j) not in seen_pairs:
                    same_ans = correct[i] == correct[j]
                    overlap = len(optsets[i] & optsets[j])
                    if same_ans and (overlap >= 2 or row[j] >= 95):
                        parent[find(i)] = find(j)
        comps = collections.defaultdict(list)
        for i in range(len(qs)):
            comps[find(i)].append(i)
        for c in comps.values():
            if len(c) > 1:
                ids = [qs[i]["id"] for i in c]
                groups.append({"subject": slug, "kind": "near", "ids": ids, "same_answer": True})
                for i in c:
                    add(slug, qs[i]["id"], "repeat (reworded, same answer)",
                        "Like " + ", ".join(f"#{x}" for x in ids if x != qs[i]["id"]))

        # Per-question checks.
        for q in qs:
            qid = q["id"]
            text = q["q"]
            opts = q["options"]
            ans = opts["ABCD".index(q["answer"])]
            if len({o.strip().lower() for o in opts}) < 4:
                add(slug, qid, "options repeat", "Two options say the same thing")
            if any(not o.strip() for o in opts):
                add(slug, qid, "empty option", "")
            if text[:1].islower():
                add(slug, qid, "starts in lowercase", text[:40])
            for part in [text, *opts]:
                m = re.search(r"\b(\w+) \1\b", part, re.I)
                if m and not m.group(1).isdigit() and m.group(1).lower() not in ("that", "had", "ha", "bye", "very", "iri"):
                    add(slug, qid, "word repeated", m.group(0))
                    break
            if "  " in text or any("  " in o for o in opts):
                add(slug, qid, "double space", "")
            if re.search(r"\s[,.?;:]", text):
                add(slug, qid, "space before punctuation", "")
            for a, b in ("()", "[]"):
                if text.count(a) != text.count(b):
                    add(slug, qid, "unbalanced brackets", "")
            t = text.strip()
            last = re.findall(r"[A-Za-z']+", t.lower())[-1:] or [""]
            connective = last[0] in {"the","a","an","is","are","was","to","of","that","called","known","as","by","for","and","or","in","on","be","means","mainly","because","it","its","from","with","at","into","use","used","by","when","after","before","were","has","have","should","can","will","would","must","about","through","shows","called"}
            if t.endswith(".") and "?" not in t and "_" not in t:
                add(slug, qid, "a statement, not a question", t[-40:])
            elif not re.search(r"[?:)_]\s*$|_{2,}|\.\.\.", t) and not connective:
                add(slug, qid, "no question asked", t[-40:])
            if re.search(r"\bis (a|an|the)? ?\w* ?of is which\b|\bis which of these\b.*\bis which\b|\b(which|what) \w+ is which of these", t, re.I) or re.search(r"^[a-z].* is which of these\?$", t):
                add(slug, qid, "garbled wording", t[:60])
            if re.match(r"^(Which of the following is correct:|Choose the right answer for:|What is the correct option for|Complete:)", t) and "_" not in t:
                add(slug, qid, "template wording (unclear)", t[:60])
            lens = sorted(len(o) for o in opts)
            if len(ans) == lens[-1] and len(ans) >= 1.6 * lens[-2] and len(ans) > 15:
                add(slug, qid, "answer gives itself away (much longer)", "")
            low = [norm(o) for o in opts]
            if any(o in ("all of the above", "none of the above", "all of these", "none of these") for o in low[:3]):
                add(slug, qid, "'all/none of the above' not last", "")
            if norm(ans) and norm(ans) in norm(text) and len(norm(ans)) > 4:
                add(slug, qid, "answer appears in the question", ans)
            if re.search(r"\b(not|except)\b", text) and not re.search(r"\b(NOT|EXCEPT)\b", text):
                if re.search(r"which .*\b(not|except)\b", text, re.I):
                    add(slug, qid, "'not/except' not in capitals", "")

    # Same question in two subjects.
    for t, where in all_norm.items():
        subs = {s for s, _ in where}
        if len(subs) > 1:
            for s, qid in where:
                add(s, qid, "also in another subject", ", ".join(f"{a} #{b}" for a, b in where if a != s))

    # Spelling (English-medium subjects).
    spell = SpellChecker()
    counts = collections.Counter()
    where = collections.defaultdict(list)
    for slug, d in subjects.items():
        if slug in FOREIGN:
            continue
        for q in d["questions"]:
            blob = " ".join([q["q"], *q["options"], q.get("explanation", "")])
            for w in re.findall(r"[A-Za-z][a-z']+", blob):
                if w[0].isupper():  # names, places
                    continue
                lw = w.lower().strip("'")
                counts[lw] += 1
                where[lw].append((slug, q["id"]))
    unknown = spell.unknown(list(counts))
    suspects = {}
    for w in unknown:
        if counts[w] > 6 or len(w) < 4:
            continue
        cand = spell.correction(w)
        if cand and cand != w:
            suspects[w] = cand
    json.dump({"suspects": {w: [c, counts[w], where[w][:20]] for w, c in sorted(suspects.items())}},
              open(OUT / "spelling_suspects.json", "w"), indent=1)

    json.dump({"issues": issues, "groups": groups}, open(OUT / "issues.json", "w"), indent=1)
    kinds = collections.Counter(k for v in issues.values() for k, _ in v)
    print("questions with issues:", len(issues))
    for k, n in kinds.most_common():
        print(f"{n:6}  {k}")
    print("duplicate groups:", collections.Counter(g["kind"] for g in groups))
    print("spelling suspects:", len(suspects))


if __name__ == "__main__":
    main()
