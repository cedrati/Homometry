"""Draws assets/clock.svg: two sets of 9 points on an 18-position clock with the same distances and the same triangles."""
import math, sys
S, N, R = [2, 5, 7, 8, 11, 14, 16, 17], 18, 105
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 330" font-family="system-ui, sans-serif">',
     '<title>Two different sets of 9 points on a clock, with the same distances and the same triangles</title>',
     '<rect width="720" height="330" rx="14" fill="#ffffff"/>']
for cx, m, other, col in ((190, 13, 10, "#e0662f"), (530, 10, 13, "#2f6fde")):
    at = lambda k, r: (cx + r * math.sin(2 * math.pi * k / N), 165 - r * math.cos(2 * math.pi * k / N))
    o.append(f'<circle cx="{cx}" cy="165" r="{R}" fill="none" stroke="#c8ceda"/>')
    x, y = at(m, R)
    for s in S:
        a, b = at(s, R); o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{a:.1f}" y2="{b:.1f}" stroke="{col}" opacity=".5"/>')
    for k in range(N):
        a, b = at(k, R)
        if k in S:
            u, v = at(k, R + 24); d = min((k - m) % N, (m - k) % N)
            o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6.5" fill="#8a94a6"/><text x="{u:.1f}" y="{v + 5:.1f}" font-size="15" text-anchor="middle" fill="#1d2433">{d}</text>')
        elif k != m: o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.2" fill="#aab2c0"/>')
    a, b = at(other, R); o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="8" fill="none" stroke="#8a94a6" stroke-dasharray="3 3"/>')
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{col}"/>')
o.append('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")
