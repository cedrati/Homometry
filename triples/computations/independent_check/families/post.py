#!/usr/bin/env python3
# Post-processing of raw leaf cones: validity check, dedupe and containment up to
# symmetry (S_m x S_m x swap A/B), output of maximal families.
import sys, random
from fractions import Fraction
from collections import Counter

def parse(fn, m):
    fams = []
    for line in open(fn):
        line = line.strip()
        if not line: continue
        parts = line.split('|')
        rays = []
        for p in parts:
            v = p.split()
            if not v: continue
            v = list(map(int, v))
            if len(v) == 4*m + 1: v = v[1:]
            assert len(v) == 4*m, (len(v), line[:50])
            rays.append(tuple(v))
        fams.append(rays)
    return fams

def rank(rows):
    M = [list(map(Fraction, r)) for r in rows]
    rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] != 0: piv = i; break
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def types_of(x, m):
    A = [(x[2*i], x[2*i+1]) for i in range(m)]
    B = [(x[2*m+2*i], x[2*m+2*i+1]) for i in range(m)]
    return A, B

def check_point(x, m):
    A, B = types_of(x, m)
    if min(x) <= 0: return 'nonpositive'
    sa = Counter(); sb = Counter()
    for p, q in A: sa.update([p, q, p+q])
    for p, q in B: sb.update([p, q, p+q])
    if sa != sb: return 'F1'
    par = Counter()
    for p, q in A + B: par.update([2*p+q, p+2*q, abs(p-q)])
    for v, c in par.items():
        if v != 0 and c % 2: return 'F2'
    for t in A:
        for u in B:
            if sorted(t) == sorted(u): return 'common'
    return None

def itemvals(rays, m):
    # per type position (0..2m-1): 6 value-vectors over rays: a,b,a+b | 2a+b,a+2b,a-b
    V = []
    for t in range(2*m):
        a = tuple(r[2*t] for r in rays); b = tuple(r[2*t+1] for r in rays)
        V.append([a, b, tuple(x+y for x, y in zip(a, b)),
                  tuple(2*x+y for x, y in zip(a, b)), tuple(x+2*y for x, y in zip(a, b)), tuple(x-y for x, y in zip(a, b))])
    return V

def class_equalities(rays, m):
    # equalities (pos1,k1,pos2,k2) or (pos1,k1,None,None)=zero holding identically on the cone
    V = itemvals(rays, m)
    zero = tuple(0 for _ in rays)
    eqs = []
    for grp in ((0, 1, 2), (3, 4, 5)):
        items = [(t, k) for t in range(2*m) for k in grp]
        cls = {}
        for it in items:
            cls.setdefault(V[it[0]][it[1]], []).append(it)
        for v, mem in cls.items():
            if v == zero:
                for it in mem: eqs.append((it[0], it[1], None, None))
            else:
                for it in mem[1:]: eqs.append((mem[0][0], mem[0][1], it[0], it[1]))
    return eqs

def contained(r1, eq2, m):
    """exists g with g(C1) subset C2 ; C2 given by its class equalities (positions of C2).
    g maps C2 position -> C1 type (A pos -> A types, or all swapped)."""
    V = itemvals(r1, m)
    zero = tuple(0 for _ in r1)
    # equalities indexed by max position for incremental check
    byp = {}
    for e in eq2:
        p1, k1, p2, k2 = e
        mx = p1 if p2 is None else max(p1, p2)
        byp.setdefault(mx, []).append(e)
    order = list(range(2*m))
    for sw in (0, 1):
        pool = [list(range(m)), list(range(m, 2*m))]
        if sw: pool = pool[::-1]
        g = [None]*(2*m); used = set()
        def ok(pos):
            for (p1, k1, p2, k2) in byp.get(pos, []):
                v1 = V[g[p1]][k1]
                v2 = zero if p2 is None else V[g[p2]][k2]
                if v1 != v2: return False
            return True
        def rec(i):
            if i == 2*m: return True
            pos = order[i]
            cand = pool[0] if pos < m else pool[1]
            for c in cand:
                if c in used: continue
                g[pos] = c; used.add(c)
                if ok(pos) and rec(i+1): return True
                used.discard(c); g[pos] = None
            return False
        if rec(0): return True
    return False

def main():
    m = int(sys.argv[1]); outfn = sys.argv[2]; fns = sys.argv[3:]
    fams = []
    for fn in fns: fams += parse(fn, m)
    print('raw families', len(fams))
    random.seed(1)
    info = []
    for rays in fams:
        d = rank(rays)
        for r in rays:
            # each ray (closure) must satisfy F1 and F2 (closed conditions)
            A, B = types_of(r, m)
            sa = Counter(); sb = Counter()
            for p, q in A: sa.update([p, q, p+q])
            for p, q in B: sb.update([p, q, p+q])
            assert sa == sb, 'ray F1'
            assert min(r) >= 0
            assert all(p >= q for p, q in A + B)
        for trial in range(5):
            w = [random.randint(1, 10**12) for _ in rays]
            x = [sum(wi*r[i] for wi, r in zip(w, rays)) for i in range(4*m)]
            res = check_point(x, m)
            assert res is None, ('generic point fails', res, rays)
        info.append((d, rays, class_equalities(rays, m)))
    # dedupe and containment
    info.sort(key=lambda z: -z[0])
    kept = []
    for d, rays, eqs in info:
        dom = False
        for d2, rays2, eqs2 in kept:
            if d2 >= d and contained(rays, eqs2, m):
                dom = True; break
        if not dom: kept.append((d, rays, eqs))
    # kept sorted by decreasing dim: a later one can't contain an earlier one of larger dim;
    # equal dims: containment means equality -> already removed.
    with open(outfn, 'w') as f:
        for d, rays, eqs in kept:
            f.write('%d %d %d ' % (m, d, len(rays)) + ' '.join(' '.join(map(str, r)) for r in rays) + '\n')
    c = Counter(d for d, _, _ in kept)
    print('maximal families', len(kept), 'by dim', sorted(c.items()))

main()
