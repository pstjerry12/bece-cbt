#!/usr/bin/env python3
import subprocess, sys
for i in range(2, 11):
    batch = f"batch_hausa_{i:02d}.pipe"
    subprocess.run([sys.executable, "-I", "make_csv.py", batch, "BECE_Hausa_1000.csv"])
