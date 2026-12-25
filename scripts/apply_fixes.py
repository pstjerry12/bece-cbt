#!/usr/bin/env python3
"""Apply the wording fixes in questions/fixes/*.json to questions/BECE_*_1000.csv.

Keys are "<subject slug>:<question number>". Safe to run again.
- manual.json, broken.json: {"q", "options"/"answer"} or {"q", "correct", "wrong", "explanation"}; {"remove": true}
- giveaway_*.json: same shape, for answers that gave themselves away
- fragments.json + fragment_overrides.json: new question text for half sentences
- eng_passages.json: the question added after each English reading passage
Then: node scripts/csv2json.mjs and copy app/public/data/*.json to flutter_examready/assets/data/.
"""
import csv, io, json, re, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "questions" / "fixes"
FILES = {
    "computer-studies": "BECE_Basic_Tech_Computer_Studies_1000.csv",
    "cultural-creative-arts": "BECE_Cultural_Creative_Arts_1000.csv",
    "english-language": "BECE_English_Language_1000.csv",
    "french-language": "BECE_French_Language_1000.csv",
    "hausa": "BECE_Hausa_1000.csv",
    "igbo-language": "BECE_Igbo_Language_1000.csv",
    "mathematics": "BECE_Mathematics_1000.csv",
    "national-values-education": "BECE_National_Values_Education_1000.csv",
    "physical-health-education": "BECE_Physical_Health_Education_1000.csv",
    "pre-vocational-studies": "BECE_Pre-Vocational_Studies_1000.csv",
}
NOT_CAPS = {"national-values-education:" + i for i in "353 387 389 482 526 932 949 960 973 978".split()} | \
           {"physical-health-education:" + i for i in "667 692 713".split()}


def load(name):
    p = FIX / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


full = {}
for name in ["manual.json", "broken.json", *sorted(p.name for p in FIX.glob("giveaway_*.json"))]:
    for key, fx in load(name).items():
        full.setdefault(key, {}).update(fx)
frag = load("fragments.json")
frag.update(load("fragment_overrides.json"))
passages = load("eng_passages.json")

TEMPLATE = re.compile(r"^Which of the following is correct: (.*?)\??$")


def english_template(t):
    m = TEMPLATE.match(t)
    if not m:
        return t
    x = m.group(1)
    rules = [
        (r"^article before (.+)$", r"Which article comes before \1?"),
        (r"^type of 'run' in 'I ran fast'$", "What part of speech is 'ran' in 'I ran fast'?"),
        (r"^type of (.+)$", r"What part of speech is \1?"),
        (r"^(past tense|singular|plural|comparative|superlative) of (.+)$", r"What is the \1 of \2?"),
        (r"^correct sentence$", "Which sentence is correct?"),
        (r"^pronoun replacing (.+)$", r"Which pronoun can replace \1?"),
        (r"^preposition in (.+)$", r"Which word is the preposition in \1?"),
        (r"^correct use of apostrophe$", "Which shows the correct use of the apostrophe?"),
        (r"^adverb describing 'slowly'$", "Which of these words is an adverb?"),
        (r"^conjunction joining (.+)$", r"Which word is the conjunction in \1?"),
        (r"^correct spelling$", "Which word is spelt correctly?"),
        (r"^subject of (.+)$", r"What is the subject of the sentence \1?"),
        (r"^object of (.+)$", r"What is the object of the sentence \1?"),
        (r"^correct punctuation$", "Which sentence is punctuated correctly?"),
        (r"^relative pronoun for a person$", "Which relative pronoun is used for a person?"),
    ]
    for pat, rep in rules:
        if re.match(pat, x):
            return re.sub(pat, rep, x)
    return f"What is the {x}?"


THE = ("main ", "best ", "correct ", "smallest ", "largest ", "function ", "purpose ", "use ", "process ",
       "practice ", "term ", "place ", "difference ", "part ", "distance ", "unit ", "plant from", "opening ",
       "exchange ", "general ")
UNCOUNT = ("money ", "farming ", "fibre called")


def pvs_grammar(t):
    m = re.match(r"^Which one is (tool|unit) (.*)$", t)
    if m:
        return (f"Which tool is {m.group(2)}" if m.group(1) == "tool" else f"What is the unit {m.group(2)}")
    fixed = {"Which of the following is calico is?": "What is calico?",
             "Which of the following is loamy soil is a mixture of?": "Loamy soil is a mixture of what?"}
    if t in fixed:
        return fixed[t]
    m = re.match(r"^Which of the following is ([a-z].*)$", t)
    if not m:
        return t
    x = m.group(1)
    if re.match(r"^(a|an|the) ", x):
        return t
    if x.startswith("what is used"):
        return "Which of these is used" + x[len("what is used"):]
    if x.startswith(("goods ", "locally produced goods", "unwanted plants")):
        return "Which of these are " + x
    if x.startswith(("buying ",)):
        return "Which of these means " + x
    if x.startswith(UNCOUNT):
        return "Which of the following is " + x
    if x.startswith("hard wood"):
        x = "hardwood" + x[len("hard wood"):]
    if x.startswith(THE):
        return "Which of the following is the " + x
    art = "an" if x[0] in "aeiou" else "a"
    return f"Which of the following is {art} {x}"


def main():
    changed = removed = 0
    for slug, fname in FILES.items():
        path = ROOT / "questions" / fname
        rows = list(csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"))))
        header, body = rows[0], rows[1:]
        c = {h.strip(): i for i, h in enumerate(header)}
        out = []
        for r in body:
            key = f"{slug}:{int(r[c['No']])}"
            before = list(r)
            fx = full.get(key, {})
            if fx.get("remove"):
                removed += 1
                continue
            if key in frag:
                r[c["Question"]] = frag[key]
            if "q" in fx:
                r[c["Question"]] = fx["q"]
            if "correct" in fx:
                pos = zlib.crc32(r[c["Question"]].encode()) % 4
                opts = list(fx["wrong"])
                opts.insert(pos, fx["correct"])
                for i, L in enumerate("ABCD"):
                    r[c[L]] = opts[i]
                r[c["Answer"]] = "ABCD"[pos]
            elif "options" in fx:
                for i, L in enumerate("ABCD"):
                    r[c[L]] = fx["options"][i]
            if "answer" in fx and "correct" not in fx:
                r[c["Answer"]] = fx["answer"]
            if "explanation" in fx:
                r[c["Explanation"]] = fx["explanation"]
            q = r[c["Question"]]
            if slug == "english-language":
                q = english_template(q)
                num = key.split(":")[1]
                if num in passages and "?" not in q:
                    q = q.rstrip() + "\n\n" + passages[num]
            if slug == "pre-vocational-studies":
                q = pvs_grammar(q)
            if key in NOT_CAPS:
                q = re.sub(r"\bnot\b", "NOT", q, count=1)
                if not q.rstrip().endswith("?"):
                    q = q.rstrip() + "?"
            q = re.sub(r"[ \t]{2,}", " ", q).strip()
            r[c["Question"]] = q
            if r != before:
                changed += 1
            out.append(r)
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
        path.write_text("\ufeff" + buf.getvalue(), encoding="utf-8")
    print(f"changed {changed}, removed {removed}")


if __name__ == "__main__":
    main()
