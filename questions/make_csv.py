"""Append a pipe-delimited question batch to a BECE CSV target.

Usage:
    python make_csv.py <batch_pipe_file> <target_csv>

Batch file format: one question per line, 11 fields separated by |
    Exam|Subject|Topic|Question|A|B|C|D|Answer|Explanation|Difficulty
(no 'No' field here — it is auto-assigned to continue the target's numbering)

The target CSV must already exist and contain only the header row
(or existing data rows, which are preserved and renumbered).
"""
import csv
import sys

FIELDS = 11


def main():
    if len(sys.argv) != 3:
        print("usage: make_csv.py <batch_pipe_file> <target_csv>")
        sys.exit(1)

    batch_path, target_path = sys.argv[1], sys.argv[2]

    # Read existing target (header + any data rows).
    try:
        with open(target_path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
    except FileNotFoundError:
        rows = []

    header = rows[0] if rows and rows[0] else [
        "No", "Exam", "Subject", "Topic", "Question",
        "A", "B", "C", "D", "Answer", "Explanation", "Difficulty",
    ]
    existing_data = [r for r in rows[1:] if r]
    next_no = len(existing_data) + 1

    new_data = []
    with open(batch_path, encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            line = line.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split("|")
            if len(parts) != FIELDS:
                raise SystemExit(
                    f"{batch_path}:{i} has {len(parts)} fields, expected {FIELDS}: {line!r}"
                )
            new_data.append([str(next_no + len(new_data))] + parts)

    with open(target_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(header)
        writer.writerows(existing_data)
        writer.writerows(new_data)

    print(
        f"appended {len(new_data)} rows to {target_path} "
        f"(now {len(existing_data) + len(new_data)} total)"
    )


if __name__ == "__main__":
    main()
