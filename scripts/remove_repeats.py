#!/usr/bin/env python3
"""Remove repeated questions from questions/BECE_*_1000.csv.

Uses the groups found by scripts/audit_bank.py (/home/claude/audit/issues.json):
the same question reworded, or the same four options and the same answer.
In each group one question is kept: the one with the fewest wording or
giveaway problems, then the lowest number. Question numbers (No) are never
changed, so saved progress keeps pointing at the right questions.

python3 scripts/remove_repeats.py   (then: node scripts/csv2json.mjs and copy
app/public/data/*.json to flutter_examready/assets/data/)
Writes the list of removed questions to questions/REMOVED_REPEATS.md.
"""
import csv
import io
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = json.load(open("/home/claude/audit/issues.json"))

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

PROBLEMS = ("no question", "statement", "garbled", "template", "lowercase",
            "answer gives", "answer appears", "word repeated", "not/except")


def main():
    report = ["# Repeated questions removed", "",
              "One question kept from each group of repeats (fewest wording problems, then lowest number).", ""]
    total = 0
    for slug, fname in FILES.items():
        path = ROOT / "questions" / fname
        raw = path.read_text(encoding="utf-8-sig")
        rows = list(csv.reader(io.StringIO(raw)))
        header, body = rows[0], rows[1:]
        col = {h.strip(): i for i, h in enumerate(header)}
        by_no = {int(r[col["No"]]): r for r in body}

        # Union the groups of this subject.
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for g in ISSUES["groups"]:
            if g["subject"] != slug:
                continue
            ids = g["ids"]
            if slug == "mathematics":
                # Keep apart questions that use different numbers.
                sig = defaultdict(list)
                for i in ids:
                    sig[tuple(sorted(re.findall(r"\d+(?:\.\d+)?", by_no[i][col["Question"]])))].append(i)
                parts = list(sig.values())
            else:
                parts = [ids]
            for part in parts:
                for i in part[1:]:
                    parent[find(i)] = find(part[0])

        members = defaultdict(list)
        for i in list(parent):
            members[find(i)].append(i)

        def problems(i):
            return sum(1 for kind, _ in ISSUES["issues"].get(f"{slug}:{i}", [])
                       if any(p in kind for p in PROBLEMS))

        remove = {}
        for group in members.values():
            if len(group) < 2:
                continue
            keep = min(group, key=lambda i: (problems(i), i))
            for i in group:
                if i != keep:
                    remove[i] = keep

        kept_rows = [r for r in body if int(r[col["No"]]) not in remove]
        out = io.StringIO()
        w = csv.writer(out, lineterminator="\n")
        w.writerow(header)
        w.writerows(kept_rows)
        path.write_text("\ufeff" + out.getvalue(), encoding="utf-8")

        subject = body[0][col["Subject"]]
        report.append(f"## {subject}: {len(body)} -> {len(kept_rows)} (removed {len(remove)})")
        report.append("")
        for i in sorted(remove):
            report.append(f"- #{i} (repeat of #{remove[i]}): {by_no[i][col['Question']]}")
        report.append("")
        total += len(remove)
        print(f"{subject:32} {len(body)} -> {len(kept_rows)}")
    report.insert(3, f"Removed {total} questions in all.\n")
    (ROOT / "questions" / "REMOVED_REPEATS.md").write_text("\n".join(report), encoding="utf-8")
    print("removed", total)


if __name__ == "__main__":
    main()
