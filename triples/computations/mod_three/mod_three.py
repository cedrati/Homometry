"""Note 30. All pairs of twins up to a given diameter (default 20): Delta = T(A) - T(B),
where T counts the triples whose two gaps are congruent modulo 3."""
import itertools, sys
from collections import Counter, defaultdict

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
pairs = Counter(); bad = Counter(); table = Counter(); small = Counter()
least = {}                       # smallest non-zero |Delta| for each case
for D in range(5, DMAX + 1):
    groups = defaultdict(list)
    for bits in range(1 << (D - 1)):
        s = 1 | bits << 1 | 1 << D
        if s > int(bin(s)[2:][::-1], 2):
            continue             # keep one of each mirror pair
        groups[tuple((s & s >> d).bit_count() for d in range(1, D + 1))].append(s)
    for g in groups.values():
        if len(g) < 2:
            continue
        info = []
        for s in g:
            p = [i for i in range(D + 1) if s >> i & 1]
            t = Counter(tuple(sorted((b - a, c - b))) for a, b, c in itertools.combinations(p, 3))
            info.append((len(p), t, sum(k for (x, y), k in t.items() if (x - y) % 3 == 0)))
        for (n, t, a), (_, u, b) in itertools.combinations(info, 2):
            m = sum((t - u).values()); delta = a - b
            case = 'n multiple of 9' if n % 9 == 0 else 'n multiple of 3, not of 9' if n % 3 == 0 else 'n not multiple of 3'
            q = {'n multiple of 9': 6, 'n multiple of 3, not of 9': 18, 'n not multiple of 3': 54}[case]
            pairs[case] += 1
            bad[case] += delta % q != 0
            if delta:
                least[case] = min(least.get(case, 10**9), abs(delta))
                bad['corollary'] += m < 18 and n % 9 != 0
            if m <= 6:
                small[n, m, abs(delta)] += 1
print('diameter up to', DMAX, '-', sum(pairs.values()), 'pairs of twins')
for case in pairs:
    print(f'  {case}: {pairs[case]} pairs, {bad[case]} exceptions, smallest non-zero |Delta|: {least.get(case)}')
print('  fewer than 18 unmatched triples, Delta not 0, n not a multiple of 9:', bad['corollary'], 'pairs')
print('  pairs with at most 6 unmatched triples (points, unmatched, |Delta|: number):')
for k in sorted(small):
    print('   ', *k, ':', small[k])
