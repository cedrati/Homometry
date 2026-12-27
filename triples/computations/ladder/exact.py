"""Exact check of the test of note 35 (partial products), with integers. python3 exact.py pairs.txt"""
import sys
from collections import Counter
from itertools import combinations


def products(mask):
    s = [i for i in range(32) if mask >> i & 1]
    return Counter((b - a) * (c - b) * (c - a) for a, b, c in combinations(s, 3))


def changes(x, y):
    """Changes of sign of G. At p, G has the sign of p^n * (products already passed) - 1."""
    d = products(x)
    d.subtract(products(y))
    up = down = 1
    n = last = count = 0
    for p, c in sorted(d.items()):
        if not c:
            continue
        a, b = up * p ** max(n, 0), down * p ** max(-n, 0)
        s = (a > b) - (a < b)
        if s and last and s != last:
            count += 1
        last = s or last
        n += c
        if c > 0:
            down *= p ** c
        else:
            up *= p ** -c
    assert up == down and n == 0  # same number of products, same total product
    return count


h = Counter(changes(*map(int, line.split())) for line in open(sys.argv[1]))
print("changes of G, exact:", *(f" {k}: {h[k]}" for k in sorted(h)))
