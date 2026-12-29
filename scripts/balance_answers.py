#!/usr/bin/env python3
"""Replace options whose right answer gave itself away by its length.
Lines: No|new answer   or   No|new answer|wrong|wrong|wrong  under #<file part>.
python3 scripts/balance_answers.py questions/new/balance_answers_01.txt"""
import csv, sys, io
from pathlib import Path
Q = Path(__file__).resolve().parent.parent / "questions"
groups, cur = {}, None
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.rstrip("\n")
    if line.startswith("#"): cur = groups.setdefault(line[1:], {})
    elif line.strip():
        p = [x.strip() for x in line.split("|")]
        assert len(p) in (2, 5), line
        cur[p[0]] = p[1:]
for name, edits in groups.items():
    f = Q / f"BECE_{name}_1000.csv"
    raw = f.read_text(encoding="utf-8-sig")
    eol = "\r\n" if "\r\n" in f.read_bytes().decode("utf-8-sig") else "\n"
    rd = csv.DictReader(io.StringIO(raw)); rows = list(rd)
    left = dict(edits); still = []
    for r in rows:
        e = left.pop(r["No"], None)
        if not e: continue
        k = r["Answer"].strip(); r[k] = e[0]
        if len(e) == 4:
            for x, w in zip([x for x in "ABCD" if x != k], e[1:]): r[x] = w
        assert len({r[x].strip().lower() for x in "ABCD"}) == 4, (name, r["No"])
        o = max(len(r[x]) for x in "ABCD" if x != k)
        if len(r[k]) - o >= 8 and len(r[k]) >= 1.5 * o: still.append(r["No"])
    assert not left, (name, left)
    buf = io.StringIO(); w = csv.DictWriter(buf, rd.fieldnames, lineterminator=eol); w.writeheader(); w.writerows(rows)
    f.write_bytes(("\ufeff" + buf.getvalue()).encode("utf-8"))
    print(name, len(edits), "changed; still long:", still)
