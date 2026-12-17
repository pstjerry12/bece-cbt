# -*- coding: utf-8 -*-
"""Merge the 10 English pipe batches into BECE_English_Language_1000.csv."""
import os
import subprocess
import sys

Q_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = "BECE_English_Language_1000.csv"


def main():
    for i in range(1, 11):
        batch = os.path.join(Q_DIR, f"batch_english_{i:02d}.pipe")
        if not os.path.exists(batch):
            print(f"missing {batch}")
            sys.exit(1)
        r = subprocess.run(
            [sys.executable, "-I", "make_csv.py",
             f"batch_english_{i:02d}.pipe", TARGET],
            cwd=Q_DIR,
        )
        if r.returncode != 0:
            print(f"make_csv.py failed on batch_english_{i:02d}.pipe")
            sys.exit(1)
    print(f"merged into {TARGET}")


if __name__ == "__main__":
    main()
