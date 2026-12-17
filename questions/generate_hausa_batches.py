# -*- coding: utf-8 -*-
"""Generate 10 pipe batches (100 rows each) for Hausa Language.

Imports verified concept-seed banks from hausa_banks.py and cycles each
through its 7 template wordings to build 250 unique-stem rows per topic.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hausa_banks import (
    VOCAB_SEEDS, VOCAB_TEMPLATES,
    GRAMMAR_SEEDS, GRAMMAR_TEMPLATES,
    NUMS_SEEDS, NUMS_TEMPLATES,
    READ_SEEDS, READ_TEMPLATES,
)

Q_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECT = "Hausa"
TOPIC_MAP = [
    ("Vocabulary & Meaning", VOCAB_SEEDS, VOCAB_TEMPLATES),
    ("Grammar & Morphology", GRAMMAR_SEEDS, GRAMMAR_TEMPLATES),
    ("Numbers, Days & Time", NUMS_SEEDS, NUMS_TEMPLATES),
    ("Reading & Comprehension", READ_SEEDS, READ_TEMPLATES),
]


def build_topic_rows(topic, seeds, templates, n=250):
    rows = []
    seen = set()
    i = 0
    while len(rows) < n:
        seed = seeds[i % len(seeds)]
        label, correct, distractors, expl = seed
        tpl = templates[(i // len(seeds)) % len(templates)]
        i += 1
        stem = tpl.format(e=label)
        if stem in seen:
            continue
        seen.add(stem)
        slot = i % 4
        arr = list(distractors)
        letters = ["A", "B", "C", "D"]
        arr.insert(slot, correct)
        rows.append(f"JSS3|{SUBJECT}|{topic}|{stem}|"
                    f"{arr[0]}|{arr[1]}|{arr[2]}|{arr[3]}|"
                    f"{letters[slot]}|{expl}")
    return rows[:n]


def assign_difficulty(rows):
    out = []
    for j, r in enumerate(rows):
        if j < 70:
            out.append(r + "|Easy")
        elif j < 90:
            out.append(r + "|Medium")
        else:
            out.append(r + "|Hard")
    return out


def generate():
    all_rows = []
    for topic, seeds, templates in TOPIC_MAP:
        all_rows.extend(build_topic_rows(topic, seeds, templates))
    assert len(all_rows) == 1000, f"expected 1000 rows, got {len(all_rows)}"

    for b in range(10):
        chunk = all_rows[b * 100:(b + 1) * 100]
        chunk = assign_difficulty(chunk)
        for r in chunk:
            fields = r.split("|")
            assert len(fields) == 11, f"bad field count {len(fields)}: {r[:60]}"
            assert fields[8] in ("A", "B", "C", "D"), f"bad answer: {fields[8]}"
            opts = fields[4:8]
            assert len(set(opts)) == 4, f"dup options: {r[:80]}"
        path = os.path.join(Q_DIR, f"batch_hausa_{b + 1:02d}.pipe")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(chunk) + "\n")
        print(f"batch_hausa_{b + 1:02d}.pipe -> {len(chunk)} rows")


if __name__ == "__main__":
    generate()
