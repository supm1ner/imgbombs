#!/usr/bin/env python3
"""
Resize SVG - changes width/height/viewBox attributes
Usage: python resize_svg.py input.svg output.svg 1920 1080
       python resize_svg.py input.svg output.svg 50%
"""
import sys
import re
import os


def resize_svg(input_file, output_file, new_width=None, new_height=None, scale=None):
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract current width/height
    w_match = re.search(r'<svg[^>]*\swidth="([^"]+)"', content)
    h_match = re.search(r'<svg[^>]*\sheight="([^"]+)"', content)

    if not w_match or not h_match:
        print("Could not find width/height in SVG")
        sys.exit(1)

    cur_w = float(w_match.group(1))
    cur_h = float(h_match.group(1))
    print(f"Current size: {cur_w} x {cur_h}")

    if scale is not None:
        new_width = cur_w * scale
        new_height = cur_h * scale
    elif new_width and not new_height:
        new_height = cur_h * (new_width / cur_w)
    elif new_height and not new_width:
        new_width = cur_w * (new_height / cur_h)

    print(f"New size: {new_width:.0f} x {new_height:.0f}")

    # Replace width and height in the <svg> tag
    content = re.sub(
        r'(<svg[^>]*\s)width="[^"]+"',
        lambda m: m.group(1) + f'width="{new_width:.0f}"',
        content
    )
    content = re.sub(
        r'(<svg[^>]*\s)height="[^"]+"',
        lambda m: m.group(1) + f'height="{new_height:.0f}"',
        content
    )

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)

    size_mb = os.path.getsize(output_file) / (1024 * 1024)
    print(f"Saved: {output_file} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage:")
        print("  python resize_svg.py input.svg output.svg 1920 1080   # absolute size")
        print("  python resize_svg.py input.svg output.svg 1920        # keep aspect ratio")
        print("  python resize_svg.py input.svg output.svg 50%         # scale by percent")
        sys.exit(1)

    inp = sys.argv[1]
    out = sys.argv[2]
    size_arg = sys.argv[3]

    if size_arg.endswith('%'):
        scale_val = float(size_arg[:-1]) / 100.0
        resize_svg(inp, out, scale=scale_val)
    elif len(sys.argv) >= 5:
        resize_svg(inp, out, new_width=float(sys.argv[3]), new_height=float(sys.argv[4]))
    else:
        resize_svg(inp, out, new_width=float(size_arg))
