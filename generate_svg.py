#!/usr/bin/env python3
"""
SVG Memory Experiment - generates a massive SVG file
"""
import sys
import os

def generate_massive_svg(output_file="massive.svg", complexity=1000):
    """
    Generate a huge SVG by repeating complex patterns.
    complexity controls how many elements are generated.
    """
    print(f"Generating SVG with complexity={complexity}...")

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write('<svg xmlns="http://www.w3.org/2000/svg" ')
        f.write('width="10000" height="10000" ')
        f.write('viewBox="0 0 10000 10000">\n')

        # Background
        f.write('<rect width="10000" height="10000" fill="#0a0a1a"/>\n')

        # Defs with gradients and filters
        f.write('<defs>\n')
        for i in range(min(complexity // 10, 500)):
            r = (i * 37) % 255
            g = (i * 73) % 255
            b = (i * 113) % 255
            f.write(f'  <radialGradient id="g{i}" cx="50%" cy="50%" r="50%">\n')
            f.write(f'    <stop offset="0%" stop-color="rgb({r},{g},{b})" stop-opacity="1"/>\n')
            f.write(f'    <stop offset="100%" stop-color="rgb({255-r},{255-g},{255-b})" stop-opacity="0"/>\n')
            f.write(f'  </radialGradient>\n')
        f.write('</defs>\n')

        # Grid of circles with gradients
        cols = int(complexity ** 0.5)
        rows = cols
        cell_w = 10000 / cols
        cell_h = 10000 / rows

        for row in range(rows):
            for col in range(cols):
                cx = col * cell_w + cell_w / 2
                cy = row * cell_h + cell_h / 2
                r = min(cell_w, cell_h) * 0.45
                grad_id = (row * cols + col) % (min(complexity // 10, 500))
                f.write(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="url(#g{grad_id})"/>\n')

        # Nested groups with transforms
        for i in range(complexity // 5):
            x = (i * 97) % 9800
            y = (i * 137) % 9800
            angle = (i * 7) % 360
            size = 10 + (i % 50)
            r = (i * 41) % 255
            g = (i * 83) % 255
            b = (i * 127) % 255
            opacity = 0.3 + (i % 7) * 0.1
            f.write(f'<g transform="translate({x},{y}) rotate({angle})">\n')
            f.write(f'  <rect x="-{size//2}" y="-{size//2}" width="{size}" height="{size}" ')
            f.write(f'fill="rgb({r},{g},{b})" opacity="{opacity:.1f}"/>\n')
            f.write(f'  <line x1="-{size}" y1="0" x2="{size}" y2="0" ')
            f.write(f'stroke="rgb({255-r},{255-g},{255-b})" stroke-width="1" opacity="{opacity:.1f}"/>\n')
            f.write(f'</g>\n')

        # Long text paths
        for i in range(complexity // 20):
            x1 = (i * 113) % 9000
            y1 = (i * 157) % 9000
            x2 = (x1 + 500) % 9500
            y2 = (y1 + 200) % 9500
            f.write(f'<path id="tp{i}" d="M{x1},{y1} Q{(x1+x2)//2},{y1-100} {x2},{y2}" fill="none"/>\n')
            f.write(f'<text font-size="8" fill="rgba(255,255,255,0.4)">')
            f.write(f'<textPath href="#tp{i}">SVG Memory Experiment Node {i} • </textPath>')
            f.write(f'</text>\n')

        # Polygon stars
        import math
        for i in range(complexity // 10):
            cx = (i * 173) % 9500
            cy = (i * 211) % 9500
            outer = 5 + (i % 30)
            inner = outer * 0.4
            points_n = 5 + (i % 8)
            pts = []
            for p in range(points_n * 2):
                angle = math.pi * p / points_n - math.pi / 2
                rad = outer if p % 2 == 0 else inner
                px = cx + rad * math.cos(angle)
                py = cy + rad * math.sin(angle)
                pts.append(f"{px:.1f},{py:.1f}")
            r = (i * 59) % 255
            g = (i * 101) % 255
            b = (i * 149) % 255
            f.write(f'<polygon points="{" ".join(pts)}" fill="rgb({r},{g},{b})" opacity="0.6"/>\n')

        f.write('</svg>\n')

    size_bytes = os.path.getsize(output_file)
    size_mb = size_bytes / (1024 * 1024)
    print(f"Done! File: {output_file}")
    print(f"Size: {size_bytes:,} bytes ({size_mb:.2f} MB)")
    return size_mb


if __name__ == "__main__":
    complexity = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    output = sys.argv[2] if len(sys.argv) > 2 else "massive.svg"
    generate_massive_svg(output, complexity)
