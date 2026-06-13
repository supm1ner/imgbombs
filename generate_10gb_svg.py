#!/usr/bin/env python3
"""
Generates a ~10 GB SVG file using buffered streaming writes.
No RAM accumulation - writes directly to disk in chunks.
"""
import os
import sys
import time
import math

TARGET_GB = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
TARGET_BYTES = int(TARGET_GB * 1024 * 1024 * 1024)
OUTPUT = sys.argv[2] if len(sys.argv) > 2 else f"massive_{int(TARGET_GB)}gb.svg"
BUF_SIZE = 8 * 1024 * 1024  # 8 MB write buffer

print(f"Target: {TARGET_GB} GB ({TARGET_BYTES:,} bytes)")
print(f"Output: {OUTPUT}")
print("Writing... (this will take a while)")

start = time.time()
written = 0
buf = []
buf_len = 0

def flush(f):
    global buf, buf_len
    f.write("".join(buf))
    buf = []
    buf_len = 0

def w(f, s):
    global written, buf, buf_len
    buf.append(s)
    buf_len += len(s)
    written += len(s)
    if buf_len >= BUF_SIZE:
        flush(f)

with open(OUTPUT, 'w', encoding='utf-8', buffering=BUF_SIZE) as f:
    w(f, '<?xml version="1.0" encoding="UTF-8"?>\n')
    w(f, '<svg xmlns="http://www.w3.org/2000/svg" width="100000" height="100000" viewBox="0 0 100000 100000">\n')
    w(f, '<rect width="100000" height="100000" fill="#050510"/>\n')

    # 200 gradients in defs
    w(f, '<defs>\n')
    for i in range(200):
        r, g, b = (i*37)%255, (i*73)%255, (i*113)%255
        w(f, f'<radialGradient id="g{i}" cx="50%" cy="50%" r="50%">'
             f'<stop offset="0%" stop-color="rgb({r},{g},{b})"/>'
             f'<stop offset="100%" stop-color="rgb({255-r},{255-g},{255-b})" stop-opacity="0"/>'
             f'</radialGradient>\n')
    w(f, '</defs>\n')

    idx = 0
    last_report = time.time()

    while written < TARGET_BYTES:
        # Batch of mixed elements per iteration
        i = idx

        # circle
        cx = (i * 97) % 99800
        cy = (i * 137) % 99800
        r  = 5 + (i % 40)
        gid = i % 200
        w(f, f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g{gid})"/>\n')

        # rotated rect
        x = (i * 173) % 99700
        y = (i * 211) % 99700
        sz = 8 + (i % 30)
        angle = (i * 7) % 360
        rc, gc2, bc = (i*59)%255, (i*101)%255, (i*149)%255
        w(f, f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" '
             f'fill="rgb({rc},{gc2},{bc})" opacity="0.6" '
             f'transform="rotate({angle},{x+sz//2},{y+sz//2})"/>\n')

        # polyline star
        cx2 = (i * 233) % 99500
        cy2 = (i * 271) % 99500
        outer = 6 + (i % 20)
        inner = outer * 0.4
        pts = []
        for p in range(10):
            ang = math.pi * p / 5 - math.pi / 2
            rad = outer if p % 2 == 0 else inner
            pts.append(f"{cx2 + rad * math.cos(ang):.1f},{cy2 + rad * math.sin(ang):.1f}")
        rs, gs, bs = (i*31)%255, (i*67)%255, (i*103)%255
        w(f, f'<polygon points="{" ".join(pts)}" fill="rgb({rs},{gs},{bs})" opacity="0.5"/>\n')

        # line
        x1 = (i * 311) % 99000
        y1 = (i * 353) % 99000
        x2 = (x1 + 200 + i % 300) % 99900
        y2 = (y1 + 100 + i % 200) % 99900
        w(f, f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
             f'stroke="rgb({rc},{gc2},{bc})" stroke-width="1" opacity="0.4"/>\n')

        idx += 1

        # Progress report every 5 seconds
        now = time.time()
        if now - last_report >= 5:
            pct = written / TARGET_BYTES * 100
            mb = written / 1024 / 1024
            speed = mb / (now - start)
            eta = (TARGET_BYTES - written) / (speed * 1024 * 1024) if speed > 0 else 0
            print(f"  {pct:.1f}% | {mb/1024:.2f} GB | {speed:.1f} MB/s | ETA {eta:.0f}s")
            last_report = now

    flush(f)
    w(f, '</svg>\n')
    flush(f)

elapsed = time.time() - start
final_size = os.path.getsize(OUTPUT)
print(f"\nDone in {elapsed:.1f}s")
print(f"File: {OUTPUT}")
print(f"Size: {final_size:,} bytes ({final_size/1024/1024/1024:.2f} GB)")
print(f"Elements written: ~{idx*4:,}")
