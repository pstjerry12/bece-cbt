#!/usr/bin/env python3
"""Merge all 10 hausa batches into one CSV."""
import subprocess
import sys

for i in range(1, 11):
    batch = f"batch_hausa_{i:02d}.pipe"
    res = subprocess.run(
        [sys.executable, "-I", "make_csv.py", batch, "BECE_Hausa_1000.csv"],
        capture_output=True, text=True
    )
    print(res.stdout.strip() or res.stderr.strip())
    if res.returncode != 0:
        print(f"FAILED on {batch}: {res.stderr}")
        break
