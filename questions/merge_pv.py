import subprocess, sys

target = "BECE_Pre-Vocational_Studies_1000.csv"
for i in range(1, 11):
    batch = f"batch_pv_{i:02d}.pipe"
    res = subprocess.run(
        [sys.executable, "-I", "make_csv.py", batch, target],
        capture_output=True, text=True,
    )
    print(batch, "->", res.stdout.strip() or res.stderr.strip())
    if res.returncode != 0:
        sys.exit(1)
