#!/usr/bin/env python3
"""Post-traitement exact des FAMILLE du moteur (Fractions seules).
Pour chaque réseau (dédoublonné par forme échelonnée réduite sur Q) :
  - trivialité : avec étiquettes croissantes, les paires triviales forment DEUX sous-espaces exacts
      T1 : b_i - a_i constant ;  T2 : b_i + a_{k-1-i} constant.  Famille triviale si span ⊂ T1 ou ⊂ T2.
  - ordre strict réalisable : existe-t-il x dans le span avec a_{i+1}-a_i >= 1 et b_{i+1}-b_i >= 1 ?
      (cône ouvert homogène ; Fourier–Motzkin exact sur les coordonnées du span.)
  Famille ADMISSIBLE = non triviale et ordre réalisable ; un point témoin entier est construit et vérifié
  (homométrie directe, points distincts, non-trivialité)."""
import sys, re, itertools
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
def rref(V):
    M = [list(map(Fr, v)) for v in V]; r = 0; n = len(M[0])
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [x/pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [x - f*y for x, y in zip(M[i], M[r])]
        r += 1
    return tuple(tuple(row) for row in M[:r])
def fm_feasible(cons, nv):
    """cons : liste de (coeffs, b) signifiant coeffs·t >= b. Renvoie un point rationnel ou None (Fourier–Motzkin exact)."""
    if nv == 0:
        return [] if all(0 >= b for _, b in cons) else None
    pos = [(c, b) for c, b in cons if c[-1] > 0]; neg = [(c, b) for c, b in cons if c[-1] < 0]; zer = [(c, b) for c, b in cons if c[-1] == 0]
    new = [(c[:-1], b) for c, b in zer]
    for (cp, bp), (cn, bn) in itertools.product(pos, neg):
        lp, ln = cp[-1], -cn[-1]
        new.append(([ln*x + lp*y for x, y in zip(cp[:-1], cn[:-1])], ln*bp + lp*bn))
    # dédoublonnage grossier
    new = list({(tuple(c), b): None for c, b in new}.keys()); new = [(list(c), b) for c, b in new]
    sol = fm_feasible(new, nv-1)
    if sol is None: return None
    lo = max([(b - sum(x*y for x, y in zip(c[:-1], sol)))/c[-1] for c, b in pos], default=None)
    hi = min([(b - sum(x*y for x, y in zip(c[:-1], sol)))/c[-1] for c, b in neg], default=None)
    if lo is not None and hi is not None and lo > hi: return None
    v = lo if lo is not None else (hi if hi is not None else Fr(0))
    if lo is not None and hi is not None: v = (lo + hi)/2
    elif lo is not None: v = lo + 1
    elif hi is not None: v = hi - 1
    return sol + [v]
def analyse(K, basis):
    n = 2*K
    oneA = [1]*K + [0]*K; oneB = [0]*K + [1]*K
    # retirer les translations : on garde les vecteurs projetés sur {a_0 = b_0 = 0}
    P = [[v[i] - v[0] for i in range(K)] + [v[K+i] - v[K] for i in range(K)] for v in basis]
    P = [list(r) for r in rref(P)] if any(any(x != 0 for x in v) for v in P) else []
    P = [r for r in P if any(x != 0 for x in r)]
    nv = len(P)
    inT1 = all(all(r[K+i] - r[i] == r[K] - r[0] for i in range(K)) for r in P)
    inT2 = all(len({r[K+i] + r[K-1-i] for i in range(K)}) == 1 for r in P)
    if inT1 or inT2: return "triviale", nv, None
    cons = []
    for side in (0, K):
        for i in range(K-1):
            cons.append(([r[side+i+1] - r[side+i] for r in P], Fr(1)))
    sol = fm_feasible(cons, nv)
    if sol is None: return "ordre impossible", nv, None
    # point témoin générique : perturber pour éviter T1/T2 et collisions, puis entier
    for trial in itertools.product(range(0, 4), repeat=nv):
        t = [s*7 + Fr(tr, 3) for s, tr in zip(sol, trial)]
        x = [sum(ti*r[j] for ti, r in zip(t, P)) for j in range(n)]
        L = 1
        for xi in x: L = L*xi.denominator//gcd(L, xi.denominator)
        xi = [int(v*L) for v in x]
        a, b = xi[:K], xi[K:]
        if any(a[i+1] <= a[i] or b[i+1] <= b[i] for i in range(K-1)): continue
        da = sorted(a[j]-a[i] for i, j in itertools.combinations(range(K), 2)); db = sorted(b[j]-b[i] for i, j in itertools.combinations(range(K), 2))
        if da != db: return "ERREUR homométrie", nv, (a, b)
        if len({b[i]-a[i] for i in range(K)}) == 1 or len({b[i]+a[K-1-i] for i in range(K)}) == 1: continue
        g = 0
        for v in a + b: g = gcd(g, v)
        return "ADMISSIBLE", nv, ([v//g for v in a], [v//g for v in b])
    return "témoin non trouvé", nv, None
K = int(sys.argv[2]); seen = {}; stats = Counter()
for line in open(sys.argv[1]):
    if not line.startswith("FAMILLE"): continue
    vecs = [list(map(int, m.split(","))) for m in re.findall(r"\[([-\d,]+)\]", line)]
    key = rref(vecs)
    if key in seen: stats["doublon"] += 1; continue
    res = analyse(K, vecs); seen[key] = res; stats[res[0] + " (param=%d)" % res[1]] += 1
print(f"k={K} : réseaux distincts = {len(seen)} ; {dict(stats)}")
for key, (st, nv, w) in seen.items():
    if st not in ("triviale", "ordre impossible"): print(st, "param=%d" % nv, "témoin", w)
