"""From the format of families/out*.txt (all gaps of A and B) to the format read by pairs/sym.cpp (gaps of A, and each gap
of B given as a side of A). Checks on the way that the sides of A and B agree identically on each family.
usage: python3 convert.py families/out6.txt > list6.txt"""
import sys
for l in open(sys.argv[1]):
    v = list(map(int, l.split())); m, d, k = v[:3]
    R = [v[3+4*m*i:3+4*m*(i+1)] for i in range(k)]
    side = lambda r, s: r[s//3*2] + r[s//3*2+1] if s % 3 == 2 else r[s//3*2+s % 3]
    assert sorted(tuple(side(r, s) for r in R) for s in range(3*m)) == sorted(tuple(side(r[2*m:], s) for r in R) for s in range(3*m))
    b = [next(s for s in range(3*m) if all(side(r, s) == r[2*m+j] for r in R)) for j in range(2*m)]
    print(m, d, k, *[x for r in R for x in r[:2*m]], *b)
