#!/usr/bin/env python3
"""Generate 10 Pre-Vocational Studies pipe batch files, 100 rows each.

Uses the concept-seed banks in pv_banks.py (40+ seeds per topic, 7 template
wordings each). Each topic yields 250 unique stems, partitioned disjointly
into 10 batches of 25. Every Answer field holds a LETTER key (A/B/C/D), and
per-batch difficulty is 70 Easy / 20 Medium / 10 Hard.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pv_banks import (
    HE_SEEDS, HE_TEMPLATES,
    AS_SEEDS, AS_TEMPLATES,
    CS_SEEDS, CS_TEMPLATES,
    TA_SEEDS, TA_TEMPLATES,
)

Q_DIR = r"C:\Users\pstjerry\BECE_CBT\questions"
SUBJECT = "Pre-Vocational Studies"

# (topic label used in the CSV Topic column, seed bank, template list)
TOPIC_MAP = [
    ("Home Economics", HE_SEEDS, HE_TEMPLATES),
    ("Agricultural Science", AS_SEEDS, AS_TEMPLATES),
    ("Commercial Studies", CS_SEEDS, CS_TEMPLATES),
    ("Technical Arts", TA_SEEDS, TA_TEMPLATES),
]


def build_topic_rows(topic, seeds, templates, n=250):
    """Build exactly n unique, valid rows for one topic (no difficulty suffix).
    Row format: Exam|Subject|Topic|Question|A|B|C|D|Answer|Explanation
    """
    rows = []
    seen = set()
    i = 0
    while len(rows) < n:
        seed = seeds[i % len(seeds)]
        label, correct, distractors, expl = seed
        tpl = templates[(i // len(seeds)) % len(templates)]
        stem = tpl.format(q=label)
        i += 1
        if stem in seen:
            continue
        seen.add(stem)
        # 4 distinct options: correct + 3 distractors
        # Rotate which slot holds the correct answer so the key isn't all-A.
        slot = i % 4
        others = distractors
        arranged = []
        di = 0
        for s in range(4):
            if s == slot:
                arranged.append(correct)
            else:
                arranged.append(others[di % 3])
                di += 1
        letter = chr(65 + slot)
        row = (f"BECE|{SUBJECT}|{topic}|{stem}|"
               f"{arranged[0]}|{arranged[1]}|{arranged[2]}|{arranged[3]}|"
               f"{letter}|{expl}")
        rows.append(row)
    return rows


def assign_difficulty(rows):
    """Append |Easy for the first 70, |Medium for next 20, |Hard for last 10."""
    out = []
    for i, r in enumerate(rows):
        if i < 70:
            out.append(r + "|Easy")
        elif i < 90:
            out.append(r + "|Medium")
        else:
            out.append(r + "|Hard")
    return out


def generate():
    per_topic_chunks = {}
    for topic, seeds, templates in TOPIC_MAP:
        rows = build_topic_rows(topic, seeds, templates, 250)
        # 250 rows -> 10 chunks of 25
        per_topic_chunks[topic] = [rows[k * 25:(k + 1) * 25] for k in range(10)]

    for b in range(10):
        batch = []
        for topic, _, _ in TOPIC_MAP:
            batch.extend(per_topic_chunks[topic][b])
        assert len(batch) == 100, f"batch {b} has {len(batch)} rows"
        batch = assign_difficulty(batch)
        # Validate: 11 fields per row, Answer is a letter, no dup options.
        for r in batch:
            parts = r.split("|")
            assert len(parts) == 11, f"bad field count: {r}"
            assert parts[8] in ("A", "B", "C", "D"), f"bad answer key: {r}"
            opts = parts[4:8]
            assert len(set(o.lower() for o in opts)) == 4, f"dup options: {r}"
        fname = f"batch_pv_{b + 1:02d}.pipe"
        with open(os.path.join(Q_DIR, fname), "w", encoding="utf-8") as f:
            f.write("\n".join(batch) + "\n")
        print(f"wrote {fname} ({len(batch)} rows)")

    print("\nAll 10 Pre-Vocational Studies batches regenerated with unique stems.")


if __name__ == "__main__":
    generate()
