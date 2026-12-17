# -*- coding: utf-8 -*-
"""Merge the 10 French Language pipe batches into the target CSV."""
import os
import subprocess
import sys

Q_DIR = os.path.dirname(os.path.abspath(__file__))
target = "BECE_French_Language_1000.csv"

for i in range(1, 11):
    batch = f"batch_french_{i:02d}.pipe"
    res = subprocess.run(
        [sys.executable, "-I", "make_csv.py", batch, target],
        capture_output=True, text=True, cwd=Q_DIR,
    )
    print(batch, "->", res.stdout.strip() or res.stderr.strip())
    if res.returncode != 0:
        sys.exit(1)
