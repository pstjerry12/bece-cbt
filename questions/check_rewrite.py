"""Check a question rewrite: only the wording may change, never the answer.

usage: python questions/check_rewrite.py [git-ref]   (default ref: origin/rewrite-base)

Compares every questions/BECE_*_1000.csv with the same file at the git ref.
FAILS if any id, subject, topic, option, answer letter or difficulty changed,
or a question was added or removed. Only the question text (column 5) and the
explanation (column 11) may change.
Then reports style problems in the NEW question text (warnings, not failures):
  not a question or clear instruction, over 25 words, answer given away,, "Which of the following", lower-case not/except.
Exit code 1 if anything FAILS.
"""
import csv, glob, io, re, subprocess, sys

ref = sys.argv[1] if len(sys.argv) > 1 else "origin/rewrite-base"
fails, warns, changed = [], {}, 0
LOCKED = [0, 1, 2, 3, 5, 6, 7, 8, 9, 11]

def warn(k, where):
    warns.setdefault(k, []).append(where)

for path in sorted(glob.glob("questions/BECE_*_1000.csv")):
    old_txt = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True, encoding="utf-8")
    if old_txt.returncode:
        fails.append(f"{path}: not found at {ref}"); continue
    old = {r[0]: r for r in list(csv.reader(io.StringIO(old_txt.stdout)))[1:]}
    new = {r[0]: r for r in list(csv.reader(open(path, encoding="utf-8")))[1:]}
    if set(old) != set(new):
        fails.append(f"{path}: question ids added or removed")
    name = path.split("BECE_")[1].replace("_1000.csv", "")
    for qid, r in new.items():
        o = old.get(qid)
        if not o: continue
        for c in LOCKED:
            if c < len(o) and r[c] != o[c]:
                fails.append(f"{name} id {qid}: column {c+1} changed ({o[c]!r} -> {r[c]!r})")
        q = r[4].strip()
        if q != o[4].strip(): changed += 1
        IMP = r"^(Find|Select|Pick|Choose|Calculate|Simplify|Solve|Evaluate|Translate|Complete|Identify|Give|Express|Convert|Work out|Write|Name|Round|Change|Make|Factori[sz]e|Expand|Arrange|Subtract|Add|Multiply|Divide|Estimate|Read|Fill|State|Match)\b"
        if not re.search(r"(\?|:|_{3,})\s*$|_{3,}", q) and not (re.match(IMP, q) and q.endswith(".")):
            warn("not a question or clear instruction", f"{name} {qid}")
        if not q.endswith("?") and any(o.strip() and re.search(r"\b" + re.escape(o.strip().lower()) + r"\b", q.lower()) for o in [r[5], r[6], r[7], r[8]] if len(o.strip()) > 3):
            warn("question text contains an option (may give away the answer)", f"{name} {qid}")
        if len(q.split()) > 25 and "\n" not in q and not re.search(r"read|passage|sentence", q, re.I):
            warn("over 25 words", f"{name} {qid}")
        if re.search(r"which of the following", q, re.I): warn("'Which of the following'", f"{name} {qid}")
        if re.search(r"\b(not|except)\b", q) and not re.search(r"\b(NOT|EXCEPT)\b", q): warn("lower-case not/except", f"{name} {qid}")

print(f"Questions reworded: {changed}")
for k, v in warns.items():
    print(f"WARN {k}: {len(v)}  e.g. {', '.join(v[:5])}")
if fails:
    print(f"FAIL: {len(fails)} locked fields changed")
    for f in fails[:40]: print("  ", f)
    sys.exit(1)
print("PASS: no answer, option, topic or difficulty changed")
