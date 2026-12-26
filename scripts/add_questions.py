#!/usr/bin/env python3
"""Add a checked batch of new questions to a subject's CSV.

python3 scripts/add_questions.py <subject slug> <batch file>
Batch lines: TOPIC|DIFFICULTY|QUESTION|CORRECT|WRONG1|WRONG2|WRONG3|EXPLANATION
New questions get the next free numbers; the right answer's letter is set from
the question text (crc32 % 4), so answers spread evenly over A-D. Refuses a
batch with a bad line, a topic the subject does not have, two options the
same, or a question already in the bank. Then run node scripts/csv2json.mjs
and copy app/public/data/*.json to flutter_examready/assets/data/.
"""
import csv, io, re, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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
    # Drafts live in questions/draft/ (not loaded by the app) until checked.
    "yoruba-language": "BECE_Yoruba_Language_1000.csv",
    "basic-science": "BECE_Basic_Science_1000.csv",
    "business-studies": "BECE_Business_Studies_1000.csv",
    "history": "BECE_History_1000.csv",
    "christian-religious-studies": "draft/BECE_Christian_Religious_Studies_1000.csv",
}
NEW = {"yoruba-language": ("Yoruba Language", ["Language", "Literature", "Culture"]),
       "basic-science": ("Basic Science", ["Living Things", "Environment", "Energy", "Science and Development"]),
       "business-studies": ("Business Studies", ["Commerce", "Entrepreneurship", "Book-keeping", "Office Practice", "Keyboarding"]),
       "history": ("History", ["Meaning of History", "Early Civilisations", "Pre-colonial States", "Western Sudan Empires", "External Contacts and Trade", "Colonial Nigeria"]),
       "christian-religious-studies": ("Christian Religious Studies", ["Old Testament", "Life and Ministry of Jesus", "The Early Church", "Christian Living"])}


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t.lower())).strip()


def main(slug, batch):
    path = ROOT / "questions" / FILES[slug]
    if not path.exists():
        path.write_text("\ufeffNo,Exam,Subject,Topic,Question,A,B,C,D,Answer,Explanation,Difficulty\n", encoding="utf-8")
    rows = list(csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"))))
    header, body = rows[0], rows[1:]
    c = {h.strip(): i for i, h in enumerate(header)}
    if body:
        topics = {r[c["Topic"]] for r in body} | set(NEW.get(slug, ("", []))[1])
        subject, exam = body[0][c["Subject"]], body[0][c["Exam"]]
    else:
        subject, topics = NEW[slug][0], set(NEW[slug][1])
        exam = "JSS3"
    seen = {norm(r[c["Question"]]) for r in body}
    # Numbers 1-1000 were used by the original bank (some removed since); never reuse them.
    nxt = max(0 if (slug in NEW and not body) else 1000, 0, *(int(r[c["No"]]) for r in body)) + 1
    new = []
    for n, line in enumerate(Path(batch).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        p = [x.strip() for x in line.split("|")]
        if len(p) != 8:
            sys.exit(f"line {n}: needs 8 parts, has {len(p)}")
        topic, level, q, correct, *wrong, expl = p
        if topic not in topics:
            sys.exit(f"line {n}: unknown topic {topic!r}")
        if level not in ("Easy", "Medium", "Hard"):
            sys.exit(f"line {n}: difficulty {level!r}")
        if len({x.lower() for x in [correct, *wrong]}) < 4:
            sys.exit(f"line {n}: two options are the same")
        if norm(q) in seen:
            sys.exit(f"line {n}: already in the bank: {q}")
        seen.add(norm(q))
        pos = zlib.crc32(q.encode()) % 4
        opts = list(wrong)
        opts.insert(pos, correct)
        row = [""] * len(header)
        row[c["No"]], row[c["Exam"]], row[c["Subject"]], row[c["Topic"]] = str(nxt), exam, subject, topic
        row[c["Question"]] = q
        for i, L in enumerate("ABCD"):
            row[c[L]] = opts[i]
        row[c["Answer"]], row[c["Explanation"]], row[c["Difficulty"]] = "ABCD"[pos], expl, level
        new.append(row)
        nxt += 1
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(body + new)
    path.write_text("\ufeff" + buf.getvalue(), encoding="utf-8")
    print(f"{subject}: added {len(new)}, now {len(body) + len(new)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
