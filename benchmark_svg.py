#!/usr/bin/env python3
"""
Benchmark SVG generation at different complexity levels
"""
import subprocess
import os
import time

levels = [100, 500, 1000, 5000, 10000, 50000]

print(f"{'Complexity':>12} | {'Time (s)':>10} | {'Size (MB)':>10} | {'Elements est.':>15}")
print("-" * 58)

for level in levels:
    fname = f"test_{level}.svg"
    start = time.time()
    result = subprocess.run(
        ["python", "generate_svg.py", str(level), fname],
        capture_output=True, text=True
    )
    elapsed = time.time() - start

    if os.path.exists(fname):
        size_mb = os.path.getsize(fname) / (1024 * 1024)
        # rough element count from output
        lines = result.stdout.strip().split('\n')
        print(f"{level:>12} | {elapsed:>10.2f} | {size_mb:>10.2f} | {'~' + str(level * 2):>15}")
        # cleanup small files, keep large ones
        if size_mb < 50:
            os.remove(fname)
        else:
            print(f"  -> Kept {fname} ({size_mb:.1f} MB)")
    else:
        print(f"{level:>12} | FAILED")
        print(result.stderr)
