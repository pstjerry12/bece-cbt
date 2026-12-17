import subprocess
import sys

for i in range(3, 11):
    batch = f"batch_pv_{i:02d}.pipe"
    res = subprocess.run([sys.executable, "-I", "make_csv.py", batch, "BECE_Pre-Vocational_Studies_1000.csv"], capture_output=True, text=True)
    print(res.stdout.strip())
